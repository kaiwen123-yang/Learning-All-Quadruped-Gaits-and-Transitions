"""Observation helpers for the P6.4 RL smoke task."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

import numpy as np

from .action_interface import split_action, validate_action
from .rl_env_spec import RL_ENV_SPEC


@dataclass(frozen=True)
class CpgStateSummary:
    r: tuple[float, float, float, float]
    r_dot: tuple[float, float, float, float]
    theta: tuple[float, float, float, float]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def default_cpg_state_summary(action: Sequence[float]) -> CpgStateSummary:
    mu, _omega = split_action(action)
    return CpgStateSummary(
        r=tuple(float(v) for v in mu),
        r_dot=(0.0, 0.0, 0.0, 0.0),
        theta=(0.0, 0.0, 0.0, 0.0),
    )


def _vector(values: Sequence[float], dim: int, name: str) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    if arr.shape != (dim,):
        raise ValueError(f"{name} must have shape ({dim},)")
    if not np.all(np.isfinite(arr)):
        raise ValueError(f"{name} must be finite")
    return arr


def build_smoke_observation(
    *,
    q: Sequence[float],
    dq: Sequence[float],
    last_action: Sequence[float],
    cpg_state: CpgStateSummary | None = None,
    command_velocity: Sequence[float] = (0.0, 0.0, 0.0),
    gait_id: float = 0.0,
) -> np.ndarray:
    action = validate_action(last_action)
    cpg = cpg_state or default_cpg_state_summary(action)
    parts = [
        _vector(q, 12, "q"),
        _vector(dq, 12, "dq"),
        _vector(action, 8, "last_action"),
        _vector(cpg.r, 4, "cpg.r"),
        _vector(cpg.r_dot, 4, "cpg.r_dot"),
        _vector(cpg.theta, 4, "cpg.theta"),
        _vector(command_velocity, 3, "command_velocity"),
        _vector((gait_id,), 1, "gait_id"),
    ]
    obs = np.concatenate(parts)
    if obs.shape != (RL_ENV_SPEC.observation_dim,):
        raise ValueError("observation dimension mismatch")
    return obs
