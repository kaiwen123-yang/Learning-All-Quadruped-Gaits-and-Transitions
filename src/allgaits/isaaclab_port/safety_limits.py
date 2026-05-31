"""Conservative joint target gates for offline Go2 command-path smokes."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Mapping, Sequence

import numpy as np

from .joint_order import GO2_CONTROL_JOINT_ORDER
from .kinematics import Go2KinematicModel, JointLimit


NOMINAL_LEG_Q: tuple[float, float, float] = (0.0, 0.8, -1.5)
DEFAULT_JOINT_LIMIT_MARGIN_RAD = 0.05
DEFAULT_MAX_TARGET_DELTA_RAD = 0.15
DEFAULT_MAX_FOOT_DELTA_M = 0.015


@dataclass(frozen=True)
class CommandSafetyConfig:
    joint_limit_margin_rad: float = DEFAULT_JOINT_LIMIT_MARGIN_RAD
    max_target_delta_rad: float = DEFAULT_MAX_TARGET_DELTA_RAD
    max_foot_delta_m: float = DEFAULT_MAX_FOOT_DELTA_M
    sends_real_robot_commands: bool = False
    training_allowed: bool = False


@dataclass(frozen=True)
class CommandSafetyResult:
    success: bool
    violations: tuple[str, ...]
    min_margin_rad: float
    max_abs_delta_rad: float

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def nominal_pose_control_order() -> tuple[float, ...]:
    return tuple(value for _leg in ("FR", "FL", "RR", "RL") for value in NOMINAL_LEG_Q)


def joint_limits_by_name(model: Go2KinematicModel) -> dict[str, JointLimit]:
    limits: dict[str, JointLimit] = {}
    for name in GO2_CONTROL_JOINT_ORDER:
        joint = model.joints[name]
        if joint.limit is None:
            raise ValueError(f"joint {name} has no URDF limit")
        limits[name] = joint.limit
    return limits


def validate_nominal_pose(model: Go2KinematicModel, config: CommandSafetyConfig | None = None) -> CommandSafetyResult:
    return validate_control_order_joint_targets(
        nominal_pose_control_order(),
        model,
        reference=nominal_pose_control_order(),
        config=config or CommandSafetyConfig(max_target_delta_rad=0.0),
    )


def validate_control_order_joint_targets(
    q_des: Sequence[float],
    model: Go2KinematicModel,
    *,
    reference: Sequence[float] | None = None,
    config: CommandSafetyConfig = CommandSafetyConfig(),
) -> CommandSafetyResult:
    q = np.asarray(q_des, dtype=float)
    if q.shape != (len(GO2_CONTROL_JOINT_ORDER),):
        raise ValueError(f"q_des must have shape ({len(GO2_CONTROL_JOINT_ORDER)},)")
    if not np.all(np.isfinite(q)):
        raise ValueError("q_des must contain only finite values")
    ref = np.asarray(reference if reference is not None else nominal_pose_control_order(), dtype=float)
    if ref.shape != q.shape:
        raise ValueError("reference must match q_des shape")
    limits = joint_limits_by_name(model)
    violations: list[str] = []
    margins: list[float] = []
    for index, joint_name in enumerate(GO2_CONTROL_JOINT_ORDER):
        limit = limits[joint_name]
        lower = limit.lower + config.joint_limit_margin_rad
        upper = limit.upper - config.joint_limit_margin_rad
        lower_margin = float(q[index] - limit.lower)
        upper_margin = float(limit.upper - q[index])
        margins.extend([lower_margin, upper_margin])
        if q[index] < lower or q[index] > upper:
            violations.append(
                f"{joint_name}={q[index]:.6f} outside conservative range [{lower:.6f}, {upper:.6f}]"
            )
    delta = np.abs(q - ref)
    max_delta = float(np.max(delta)) if delta.size else 0.0
    if max_delta > config.max_target_delta_rad:
        violations.append(f"max target delta {max_delta:.6f} exceeds {config.max_target_delta_rad:.6f} rad")
    if config.sends_real_robot_commands:
        violations.append("real robot commands are forbidden")
    if config.training_allowed:
        violations.append("training is forbidden for P6.2 command-path smoke")
    return CommandSafetyResult(
        success=not violations,
        violations=tuple(violations),
        min_margin_rad=float(min(margins)) if margins else float("nan"),
        max_abs_delta_rad=max_delta,
    )


def clamp_foot_delta(delta: Sequence[float], config: CommandSafetyConfig = CommandSafetyConfig()) -> tuple[np.ndarray, bool]:
    arr = np.asarray(delta, dtype=float)
    if arr.shape != (3,):
        raise ValueError("foot delta must have shape (3,)")
    norm = float(np.linalg.norm(arr))
    if norm <= config.max_foot_delta_m:
        return arr, False
    return arr * (config.max_foot_delta_m / norm), True


def limits_summary(model: Go2KinematicModel) -> dict[str, dict[str, float | None]]:
    return {
        name: {
            "lower": limit.lower,
            "upper": limit.upper,
            "effort": limit.effort,
            "velocity": limit.velocity,
        }
        for name, limit in joint_limits_by_name(model).items()
    }
