"""RL action adapter for the bounded P6.4 AllGaits-Go2 smoke task."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

import numpy as np

from .action_interface import DEFAULT_ACTION_SPEC, validate_action
from .action_to_joint_targets import action_to_joint_targets
from .joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, reorder_values
from .kinematics import Go2KinematicModel, load_go2_kinematic_model
from .safety_limits import CommandSafetyConfig, nominal_pose_control_order, validate_control_order_joint_targets


@dataclass(frozen=True)
class RLSafeJointCommand:
    gait_name: str
    action: tuple[float, ...]
    q_neutral_control_order: tuple[float, ...]
    q_des_control_order: tuple[float, ...]
    q_cmd_control_order: tuple[float, ...]
    q_cmd_urdf_order: tuple[float, ...]
    raw_max_delta_rad: float
    runtime_max_delta_rad: float
    blend_alpha: float
    command_path_success: bool
    joint_limits_validated: bool
    messages: tuple[str, ...]
    imports_isaac_runtime: bool = False
    sends_real_robot_commands: bool = False
    sends_torque_commands: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def blend_to_runtime_delta(
    q_neutral: Sequence[float],
    q_des: Sequence[float],
    max_runtime_delta_rad: float,
) -> tuple[np.ndarray, float, float]:
    if max_runtime_delta_rad <= 0.0:
        raise ValueError("max_runtime_delta_rad must be positive")
    neutral = np.asarray(q_neutral, dtype=float)
    desired = np.asarray(q_des, dtype=float)
    if neutral.shape != desired.shape:
        raise ValueError("q_neutral and q_des must have matching shapes")
    if not np.all(np.isfinite(neutral)) or not np.all(np.isfinite(desired)):
        raise ValueError("joint targets must be finite")
    delta = desired - neutral
    raw_max = float(np.max(np.abs(delta))) if delta.size else 0.0
    if raw_max <= max_runtime_delta_rad or raw_max <= 0.0:
        return desired.copy(), 1.0, raw_max
    alpha = (max_runtime_delta_rad * 0.999) / raw_max
    return neutral + alpha * delta, float(alpha), raw_max


def action_to_safe_joint_command(
    gait_name: str,
    action: Sequence[float] | np.ndarray,
    *,
    model: Go2KinematicModel | None = None,
    max_runtime_delta_rad: float = 0.03,
) -> RLSafeJointCommand:
    validated_action = validate_action(action, DEFAULT_ACTION_SPEC)
    active_model = model or load_go2_kinematic_model()
    offline = action_to_joint_targets(gait_name, validated_action, model=active_model)
    q_neutral = np.asarray(nominal_pose_control_order(), dtype=float)
    q_des = np.asarray(offline.q_des_go2_control_order, dtype=float)
    q_cmd, alpha, raw_max = blend_to_runtime_delta(q_neutral, q_des, max_runtime_delta_rad)
    safety = validate_control_order_joint_targets(
        q_cmd,
        active_model,
        reference=q_neutral,
        config=CommandSafetyConfig(max_target_delta_rad=max_runtime_delta_rad),
    )
    runtime_max = float(np.max(np.abs(q_cmd - q_neutral))) if q_cmd.size else 0.0
    messages = tuple(list(offline.messages) + list(safety.violations))
    return RLSafeJointCommand(
        gait_name=offline.gait_name,
        action=tuple(float(v) for v in validated_action),
        q_neutral_control_order=tuple(float(v) for v in q_neutral),
        q_des_control_order=tuple(float(v) for v in q_des),
        q_cmd_control_order=tuple(float(v) for v in q_cmd),
        q_cmd_urdf_order=reorder_values(tuple(float(v) for v in q_cmd), CONTROL_TO_NORMALIZED_URDF_INDICES),
        raw_max_delta_rad=raw_max,
        runtime_max_delta_rad=runtime_max,
        blend_alpha=alpha,
        command_path_success=bool(offline.success and safety.success and runtime_max <= max_runtime_delta_rad),
        joint_limits_validated=bool(safety.success),
        messages=messages,
    )
