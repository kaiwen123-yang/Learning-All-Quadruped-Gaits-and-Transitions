#!/usr/bin/env python3
"""Audit Go2 kinematic chains from the normalized URDF without Isaac imports."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
import json
import os
from pathlib import Path
import xml.etree.ElementTree as ET


LEGS = ("FR", "FL", "RR", "RL")
CONTROL_JOINT_ORDER = (
    "FR_hip_joint",
    "FR_thigh_joint",
    "FR_calf_joint",
    "FL_hip_joint",
    "FL_thigh_joint",
    "FL_calf_joint",
    "RR_hip_joint",
    "RR_thigh_joint",
    "RR_calf_joint",
    "RL_hip_joint",
    "RL_thigh_joint",
    "RL_calf_joint",
)
REQUIRED_REORDER = (3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8)


@dataclass(frozen=True)
class JointAudit:
    name: str
    joint_type: str
    parent: str
    child: str
    origin_xyz: list[float]
    origin_rpy: list[float]
    axis: list[float] | None
    lower: float | None
    upper: float | None
    effort: float | None
    velocity: float | None


def _floats(value: str | None, expected: int, default: tuple[float, ...]) -> list[float]:
    if value is None:
        return list(default)
    parts = [float(part) for part in value.split()]
    if len(parts) != expected:
        raise ValueError(f"expected {expected} floats, got {value!r}")
    return parts


def _limit_float(limit: ET.Element | None, name: str) -> float | None:
    if limit is None or limit.get(name) is None:
        return None
    return float(limit.get(name, "nan"))


def parse_urdf(urdf_path: Path) -> tuple[list[str], dict[str, JointAudit]]:
    root = ET.parse(urdf_path).getroot()
    links = [link.attrib["name"] for link in root.findall("link")]
    joints: dict[str, JointAudit] = {}
    for joint in root.findall("joint"):
        name = joint.attrib["name"]
        origin = joint.find("origin")
        axis = joint.find("axis")
        limit = joint.find("limit")
        joints[name] = JointAudit(
            name=name,
            joint_type=joint.attrib.get("type", ""),
            parent=joint.find("parent").attrib["link"],
            child=joint.find("child").attrib["link"],
            origin_xyz=_floats(origin.get("xyz") if origin is not None else None, 3, (0.0, 0.0, 0.0)),
            origin_rpy=_floats(origin.get("rpy") if origin is not None else None, 3, (0.0, 0.0, 0.0)),
            axis=_floats(axis.get("xyz") if axis is not None else None, 3, (0.0, 0.0, 0.0))
            if axis is not None
            else None,
            lower=_limit_float(limit, "lower"),
            upper=_limit_float(limit, "upper"),
            effort=_limit_float(limit, "effort"),
            velocity=_limit_float(limit, "velocity"),
        )
    return links, joints


def chain_for_leg(leg: str, joints: dict[str, JointAudit]) -> dict[str, object]:
    chain_names = [f"{leg}_hip_joint", f"{leg}_thigh_joint", f"{leg}_calf_joint"]
    foot_joint_name = f"{leg}_foot_joint"
    missing = [name for name in [*chain_names, foot_joint_name] if name not in joints]
    chain_joints = [asdict(joints[name]) for name in chain_names if name in joints]
    foot_joint = asdict(joints[foot_joint_name]) if foot_joint_name in joints else None
    return {
        "leg": leg,
        "movable_joint_names": chain_names,
        "foot_joint_name": foot_joint_name,
        "chain_joints": chain_joints,
        "foot_joint": foot_joint,
        "foot_link": f"{leg}_foot",
        "contact_link_candidates": [f"{leg}_foot", f"{leg}_calflower", f"{leg}_calflower1"],
        "missing": missing,
    }


def write_markdown(payload: dict[str, object], path: Path) -> None:
    chains = payload["chains"]
    revolute = payload["revolute_joints"]
    lines: list[str] = [
        "# P6.2 Go2 Kinematic Chain Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- normalized_urdf: `{payload['normalized_urdf']}`",
        f"- raw_movable_order: `{payload['raw_movable_order']}`",
        f"- required_reorder: `{payload['required_reorder']}`",
        "",
        "## Chains",
        "",
        "| Leg | Movable chain | Foot link | Contact candidates | Missing |",
        "|---|---|---|---|---|",
    ]
    for chain in chains:
        lines.append(
            f"| {chain['leg']} | `{ ' -> '.join(chain['movable_joint_names']) }` | "
            f"`{chain['foot_link']}` | `{', '.join(chain['contact_link_candidates'])}` | "
            f"`{chain['missing']}` |"
        )
    lines.extend(
        [
            "",
            "## Revolute Joint Axes And Limits",
            "",
            "| Joint | Parent | Child | Origin xyz | Axis | Lower | Upper | Effort | Velocity |",
            "|---|---|---|---|---|---:|---:|---:|---:|",
        ]
    )
    for joint in revolute:
        lines.append(
            f"| `{joint['name']}` | `{joint['parent']}` | `{joint['child']}` | "
            f"`{joint['origin_xyz']}` | `{joint['axis']}` | {joint['lower']} | {joint['upper']} | "
            f"{joint['effort']} | {joint['velocity']} |"
        )
    lines.extend(["", "## Ambiguities", ""])
    for item in payload["ambiguities"]:
        lines.append(f"- {item}")
    lines.extend(["", "## Boundary", "", "- This audit does not import Isaac Lab, start simulation, train, or send commands."])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    workspace = Path(
        os.environ.get(
            "CANONICAL_WORKSPACE_ROOT",
            "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions",
        )
    )
    urdf_path = Path(
        os.environ.get(
            "NORMALIZED_GO2_URDF",
            "/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/normalized/go2_description_normalized.urdf",
        )
    )
    report_dir = workspace / "reports" / "p6_2"
    report_dir.mkdir(parents=True, exist_ok=True)
    links, joints = parse_urdf(urdf_path)
    revolute = [asdict(joint) for joint in joints.values() if joint.joint_type in {"revolute", "continuous"}]
    fixed = [asdict(joint) for joint in joints.values() if joint.joint_type == "fixed"]
    chains = [chain_for_leg(leg, joints) for leg in LEGS]
    raw_movable_order = [joint["name"] for joint in revolute]
    missing_limits = [
        joint["name"]
        for joint in revolute
        if joint["lower"] is None or joint["upper"] is None or joint["effort"] is None or joint["velocity"] is None
    ]
    missing_axes = [joint["name"] for joint in revolute if joint["axis"] is None]
    missing_chain_items = [item for chain in chains for item in chain["missing"]]
    status = "passed" if not missing_limits and not missing_axes and not missing_chain_items else "failed"
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "normalized_urdf": str(urdf_path),
        "link_count": len(links),
        "joint_count": len(joints),
        "revolute_joint_count": len(revolute),
        "fixed_joint_count": len(fixed),
        "chains": chains,
        "revolute_joints": revolute,
        "fixed_joints": fixed,
        "raw_movable_order": raw_movable_order,
        "control_joint_order": list(CONTROL_JOINT_ORDER),
        "required_reorder": list(REQUIRED_REORDER),
        "allgaits_mapping": {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"},
        "missing_limits": missing_limits,
        "missing_axes": missing_axes,
        "missing_chain_items": missing_chain_items,
        "ambiguities": [
            "Foot contact semantics should prefer *_foot sphere links, but *_calflower and *_calflower1 also contain collision geometry.",
            "All hip axes are +X and all thigh/calf axes are +Y; mirror behavior is encoded in origins and meshes rather than joint axis signs.",
            "Rear thigh limits differ from front thigh limits and must be kept leg-specific.",
            "The known upstream config typo Fl_thigh_joint -> FL_thigh_joint remains a config issue, not a normalized URDF joint-name issue.",
        ],
        "imports_isaac_runtime": False,
        "launches_simulation": False,
        "launches_training": False,
        "sends_commands": False,
    }
    json_path = report_dir / "go2_kinematic_chain_audit.json"
    md_path = report_dir / "go2_kinematic_chain_audit.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_markdown(payload, md_path)
    print(f"status={status}")
    print(f"json={json_path}")
    print(f"markdown={md_path}")
    return 0 if status == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
