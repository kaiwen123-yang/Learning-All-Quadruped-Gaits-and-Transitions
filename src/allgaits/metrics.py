"""Placeholder metrics for later strict reproduction stages."""

from __future__ import annotations

import numpy as np


def mean_abs_phase_velocity(theta: np.ndarray, dt: float) -> float:
    """Return a compact diagnostic for smoke-test phase progression."""

    theta = np.asarray(theta, dtype=float)
    unwrapped = np.unwrap(theta, axis=0)
    return float(np.mean(np.abs(np.diff(unwrapped, axis=0) / dt)))
