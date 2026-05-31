"""URDF-driven Go2 leg kinematics for offline command-path checks.

This module deliberately has no Isaac Lab dependency.  It parses the normalized
Go2 URDF and evaluates FK from the URDF origins and joint axes so IK tests do
not need to guess mirror/sign conventions.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Sequence
import math
import xml.etree.ElementTree as ET

import numpy as np

from .asset_paths import get_normalized_go2_urdf


GO2_LEGS: tuple[str, ...] = ("FR", "FL", "RR", "RL")


@dataclass(frozen=True)
class JointLimit:
    lower: float
    upper: float
    effort: float | None = None
    velocity: float | None = None

    @property
    def midpoint(self) -> float:
        return 0.5 * (self.lower + self.upper)


@dataclass(frozen=True)
class UrdfJoint:
    name: str
    joint_type: str
    parent: str
    child: str
    origin_xyz: tuple[float, float, float]
    origin_rpy: tuple[float, float, float]
    axis: tuple[float, float, float] | None
    limit: JointLimit | None


@dataclass(frozen=True)
class LegKinematicChain:
    leg: str
    movable_joint_names: tuple[str, str, str]
    foot_joint_name: str
    foot_link: str


@dataclass(frozen=True)
class Go2KinematicModel:
    links: tuple[str, ...]
    joints: Mapping[str, UrdfJoint]
    chains: Mapping[str, LegKinematicChain]
    raw_movable_joint_order: tuple[str, ...]

    def joint_limits(self, joint_names: Sequence[str]) -> tuple[JointLimit, ...]:
        limits: list[JointLimit] = []
        for name in joint_names:
            joint = self.joints[name]
            if joint.limit is None:
                raise ValueError(f"joint {name} has no URDF limit")
            limits.append(joint.limit)
        return tuple(limits)


def rpy_to_matrix(rpy: Sequence[float]) -> np.ndarray:
    """Return a URDF roll-pitch-yaw rotation matrix."""

    roll, pitch, yaw = [float(value) for value in rpy]
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    rx = np.array([[1.0, 0.0, 0.0], [0.0, cr, -sr], [0.0, sr, cr]], dtype=float)
    ry = np.array([[cp, 0.0, sp], [0.0, 1.0, 0.0], [-sp, 0.0, cp]], dtype=float)
    rz = np.array([[cy, -sy, 0.0], [sy, cy, 0.0], [0.0, 0.0, 1.0]], dtype=float)
    return rz @ ry @ rx


def xyz_rpy_to_transform(xyz: Sequence[float], rpy: Sequence[float]) -> np.ndarray:
    transform = np.eye(4, dtype=float)
    transform[:3, :3] = rpy_to_matrix(rpy)
    transform[:3, 3] = np.asarray(xyz, dtype=float)
    return transform


def axis_angle_to_matrix(axis: Sequence[float], angle: float) -> np.ndarray:
    vec = np.asarray(axis, dtype=float)
    norm = float(np.linalg.norm(vec))
    if norm <= 0.0:
        raise ValueError("joint axis must be non-zero")
    x, y, z = vec / norm
    c = math.cos(float(angle))
    s = math.sin(float(angle))
    one_c = 1.0 - c
    return np.array(
        [
            [c + x * x * one_c, x * y * one_c - z * s, x * z * one_c + y * s],
            [y * x * one_c + z * s, c + y * y * one_c, y * z * one_c - x * s],
            [z * x * one_c - y * s, z * y * one_c + x * s, c + z * z * one_c],
        ],
        dtype=float,
    )


def _joint_motion_transform(joint: UrdfJoint, q_value: float) -> np.ndarray:
    if joint.joint_type in {"revolute", "continuous"}:
        if joint.axis is None:
            raise ValueError(f"joint {joint.name} is missing an axis")
        transform = np.eye(4, dtype=float)
        transform[:3, :3] = axis_angle_to_matrix(joint.axis, q_value)
        return transform
    if joint.joint_type == "fixed":
        return np.eye(4, dtype=float)
    raise ValueError(f"unsupported joint type for FK: {joint.joint_type}")


def chain_fk(
    model: Go2KinematicModel,
    leg: str,
    joint_positions: Sequence[float],
    *,
    include_foot_offset: bool = True,
) -> np.ndarray:
    """Return the Go2 foot-link origin in base frame for one leg."""

    if leg not in model.chains:
        raise ValueError(f"unknown Go2 leg: {leg}")
    q = np.asarray(joint_positions, dtype=float)
    if q.shape != (3,):
        raise ValueError("leg joint_positions must have shape (3,)")
    transform = np.eye(4, dtype=float)
    chain = model.chains[leg]
    for value, joint_name in zip(q, chain.movable_joint_names):
        joint = model.joints[joint_name]
        transform = transform @ xyz_rpy_to_transform(joint.origin_xyz, joint.origin_rpy)
        transform = transform @ _joint_motion_transform(joint, float(value))
    if include_foot_offset:
        foot_joint = model.joints[chain.foot_joint_name]
        transform = transform @ xyz_rpy_to_transform(foot_joint.origin_xyz, foot_joint.origin_rpy)
    return transform[:3, 3].copy()


def leg_joint_limits(model: Go2KinematicModel, leg: str) -> tuple[JointLimit, JointLimit, JointLimit]:
    chain = model.chains[leg]
    limits = model.joint_limits(chain.movable_joint_names)
    return (limits[0], limits[1], limits[2])


def _floats(value: str | None, expected: int, default: tuple[float, ...]) -> tuple[float, ...]:
    if value is None:
        return tuple(float(v) for v in default)
    parts = tuple(float(part) for part in value.split())
    if len(parts) != expected:
        raise ValueError(f"expected {expected} floats, got {value!r}")
    return parts


def _limit_from_element(element: ET.Element | None) -> JointLimit | None:
    if element is None or element.get("lower") is None or element.get("upper") is None:
        return None
    effort = float(element.get("effort")) if element.get("effort") is not None else None
    velocity = float(element.get("velocity")) if element.get("velocity") is not None else None
    return JointLimit(lower=float(element.get("lower", "nan")), upper=float(element.get("upper", "nan")), effort=effort, velocity=velocity)


def _parse_root(root: ET.Element) -> Go2KinematicModel:
    links = tuple(link.attrib["name"] for link in root.findall("link"))
    joints: dict[str, UrdfJoint] = {}
    for joint in root.findall("joint"):
        origin = joint.find("origin")
        axis = joint.find("axis")
        limit = joint.find("limit")
        name = joint.attrib["name"]
        joints[name] = UrdfJoint(
            name=name,
            joint_type=joint.attrib.get("type", ""),
            parent=joint.find("parent").attrib["link"],
            child=joint.find("child").attrib["link"],
            origin_xyz=_floats(origin.get("xyz") if origin is not None else None, 3, (0.0, 0.0, 0.0)),
            origin_rpy=_floats(origin.get("rpy") if origin is not None else None, 3, (0.0, 0.0, 0.0)),
            axis=_floats(axis.get("xyz") if axis is not None else None, 3, (0.0, 0.0, 0.0)) if axis is not None else None,
            limit=_limit_from_element(limit),
        )
    chains = {
        leg: LegKinematicChain(
            leg=leg,
            movable_joint_names=(f"{leg}_hip_joint", f"{leg}_thigh_joint", f"{leg}_calf_joint"),
            foot_joint_name=f"{leg}_foot_joint",
            foot_link=f"{leg}_foot",
        )
        for leg in GO2_LEGS
    }
    missing = [
        joint_name
        for chain in chains.values()
        for joint_name in (*chain.movable_joint_names, chain.foot_joint_name)
        if joint_name not in joints
    ]
    if missing:
        raise ValueError(f"URDF is missing expected Go2 chain joints: {missing}")
    raw_order = tuple(name for name, joint in joints.items() if joint.joint_type in {"revolute", "continuous"})
    return Go2KinematicModel(links=links, joints=joints, chains=chains, raw_movable_joint_order=raw_order)


def load_go2_kinematic_model(urdf_path: Path | None = None) -> Go2KinematicModel:
    path = urdf_path or get_normalized_go2_urdf()
    return _parse_root(ET.parse(path).getroot())


def load_go2_kinematic_model_from_string(urdf_text: str) -> Go2KinematicModel:
    return _parse_root(ET.fromstring(urdf_text))
