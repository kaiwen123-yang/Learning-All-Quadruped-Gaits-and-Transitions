"""Smoke-only reward for P6.4 trainer-loop sanity checks."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Mapping, Sequence

import numpy as np

from .action_interface import DEFAULT_ACTION_SPEC, validate_action


REWARD_BOUNDARY = (
    "smoke-only finite-value reward; not the AllGaits paper reward, not COT, "
    "not locomotion quality, not gait learning, and not convergence evidence"
)


@dataclass(frozen=True)
class SmokeRewardConfig:
    alive_reward: float = 0.01
    progress_reward: float = 0.001
    action_regularization_scale: float = 0.001
    command_safety_scale: float = 0.01
    joint_limit_scale: float = 1.0
    max_runtime_delta_rad: float = 0.03
    joint_limit_margin_rad: float = 0.05


@dataclass(frozen=True)
class SmokeRewardResult:
    reward: float
    components: Mapping[str, float]
    reward_finite: bool
    reward_valid: bool
    boundary: str = REWARD_BOUNDARY

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["components"] = dict(self.components)
        return data


def _as_vector(values: Sequence[float], dim: int, name: str) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    if arr.shape != (dim,):
        raise ValueError(f"{name} must have shape ({dim},)")
    return arr


def compute_smoke_reward(
    *,
    action: Sequence[float],
    q_actual: Sequence[float],
    q_cmd: Sequence[float],
    joint_lower: Sequence[float],
    joint_upper: Sequence[float],
    step_count: int,
    previous_step_count: int,
    reset_success: bool,
    command_applied: bool,
    config: SmokeRewardConfig = SmokeRewardConfig(),
) -> SmokeRewardResult:
    try:
        valid_action = validate_action(action)
        q = _as_vector(q_actual, 12, "q_actual")
        cmd = _as_vector(q_cmd, 12, "q_cmd")
        lower = _as_vector(joint_lower, 12, "joint_lower")
        upper = _as_vector(joint_upper, 12, "joint_upper")
    except ValueError:
        return SmokeRewardResult(0.0, {"invalid_input": 1.0}, True, False)

    inputs = [valid_action, q, cmd, lower, upper]
    if not all(np.all(np.isfinite(item)) for item in inputs):
        return SmokeRewardResult(0.0, {"nonfinite_input": 1.0}, True, False)

    spec = DEFAULT_ACTION_SPEC
    mu_norm = (valid_action[spec.mu_slice] - 1.5) / 0.5
    omega_norm = (valid_action[spec.omega_slice] - 4.0) / 4.0
    action_norm = np.concatenate([mu_norm, omega_norm])
    q_neutral = np.asarray([0.0, 0.8, -1.5] * 4, dtype=float)
    cmd_scale = float(np.max(np.abs(cmd - q_neutral)) / config.max_runtime_delta_rad)
    lower_safe = lower + config.joint_limit_margin_rad
    upper_safe = upper - config.joint_limit_margin_rad
    violation = np.maximum(lower_safe - q, 0.0) + np.maximum(q - upper_safe, 0.0)
    violation += np.maximum(lower_safe - cmd, 0.0) + np.maximum(cmd - upper_safe, 0.0)
    components = {
        "alive": config.alive_reward if reset_success and command_applied else 0.0,
        "progress": config.progress_reward if step_count > previous_step_count else 0.0,
        "action_regularization": -config.action_regularization_scale * float(np.mean(action_norm**2)),
        "command_safety": -config.command_safety_scale * float(cmd_scale**2),
        "joint_limit": -config.joint_limit_scale * float(np.mean((violation / config.joint_limit_margin_rad) ** 2)),
    }
    reward = float(sum(components.values()))
    if not np.isfinite(reward):
        return SmokeRewardResult(0.0, components, True, False)
    return SmokeRewardResult(reward, components, True, True)
