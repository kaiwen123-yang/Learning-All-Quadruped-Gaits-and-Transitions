"""Termination checks for the P6.4 AllGaits-Go2 RL smoke task."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class TerminationResult:
    terminated: bool
    truncated: bool
    reasons: tuple[str, ...]
    termination_checked: bool = True

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _finite(name: str, values: Sequence[float], expected_dim: int | None = None) -> tuple[bool, str | None]:
    arr = np.asarray(values, dtype=float)
    if expected_dim is not None and arr.shape != (expected_dim,):
        return False, f"{name}_shape_invalid"
    if not np.all(np.isfinite(arr)):
        return False, f"{name}_nonfinite"
    return True, None


def check_smoke_termination(
    *,
    step_count: int,
    max_episode_steps: int,
    action: Sequence[float],
    q_actual: Sequence[float],
    dq_actual: Sequence[float],
    q_cmd: Sequence[float],
    reward: float,
    joint_lower: Sequence[float],
    joint_upper: Sequence[float],
    command_path_failed: bool = False,
    asset_reset_failed: bool = False,
    joint_limit_margin_rad: float = 0.05,
) -> TerminationResult:
    reasons: list[str] = []
    for name, values, dim in (
        ("action", action, 8),
        ("q_actual", q_actual, 12),
        ("dq_actual", dq_actual, 12),
        ("q_cmd", q_cmd, 12),
        ("joint_lower", joint_lower, 12),
        ("joint_upper", joint_upper, 12),
    ):
        ok, reason = _finite(name, values, dim)
        if not ok and reason:
            reasons.append(reason)
    if not np.isfinite(float(reward)):
        reasons.append("reward_nonfinite")
    if not reasons:
        q = np.asarray(q_actual, dtype=float)
        cmd = np.asarray(q_cmd, dtype=float)
        lower = np.asarray(joint_lower, dtype=float) + joint_limit_margin_rad
        upper = np.asarray(joint_upper, dtype=float) - joint_limit_margin_rad
        if np.any(q < lower) or np.any(q > upper) or np.any(cmd < lower) or np.any(cmd > upper):
            reasons.append("joint_limit_violation")
    if command_path_failed:
        reasons.append("command_path_failure")
    if asset_reset_failed:
        reasons.append("asset_reset_failure")
    return TerminationResult(
        terminated=bool(reasons),
        truncated=step_count >= max_episode_steps,
        reasons=tuple(reasons),
    )
