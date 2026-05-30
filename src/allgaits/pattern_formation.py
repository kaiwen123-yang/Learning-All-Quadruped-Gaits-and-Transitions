"""Pattern formation from CPG states to educational foot trajectories."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class PatternFormationConfig:
    h: float = 0.28
    gc: float = 0.08
    gp: float = 0.03
    xoff: float = 0.0
    dstep: float = 0.08


def foot_trajectory(
    r: np.ndarray,
    theta: np.ndarray,
    config: PatternFormationConfig | None = None,
) -> np.ndarray:
    """Return foot trajectory array with final dimension [x, z]."""

    cfg = config or PatternFormationConfig()
    r = np.asarray(r, dtype=float)
    theta = np.asarray(theta, dtype=float)
    if r.shape != theta.shape:
        raise ValueError("r and theta must have identical shapes")
    sin_theta = np.sin(theta)
    x_foot = cfg.xoff - cfg.dstep * (r - 1.0) * np.cos(theta)
    z_foot = np.where(sin_theta > 0.0, -cfg.h + cfg.gc * sin_theta, -cfg.h + cfg.gp * sin_theta)
    return np.stack([x_foot, z_foot], axis=-1)
