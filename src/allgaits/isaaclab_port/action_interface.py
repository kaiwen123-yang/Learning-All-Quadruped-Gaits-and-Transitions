"""AllGaits CPG action validation for the Isaac Lab Go2 port."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class ActionSpec:
    """Paper action interface: a=[mu, omega] in R^8."""

    mu_min: float = 1.0
    mu_max: float = 2.0
    omega_hz_min: float = 0.0
    omega_hz_max: float = 8.0
    action_dim: int = 8

    @property
    def mu_slice(self) -> slice:
        return slice(0, 4)

    @property
    def omega_slice(self) -> slice:
        return slice(4, 8)


DEFAULT_ACTION_SPEC = ActionSpec()


def _as_action_array(action: Sequence[float] | np.ndarray, spec: ActionSpec) -> np.ndarray:
    arr = np.asarray(action, dtype=float)
    if arr.shape != (spec.action_dim,):
        raise ValueError(f"action must have shape ({spec.action_dim},)")
    if not np.all(np.isfinite(arr)):
        raise ValueError("action must contain only finite values")
    return arr


def validate_action(action: Sequence[float] | np.ndarray, spec: ActionSpec = DEFAULT_ACTION_SPEC) -> np.ndarray:
    arr = _as_action_array(action, spec)
    mu = arr[spec.mu_slice]
    omega_hz = arr[spec.omega_slice]
    if np.any(mu < spec.mu_min) or np.any(mu > spec.mu_max):
        raise ValueError(f"mu values must be in [{spec.mu_min}, {spec.mu_max}]")
    if np.any(omega_hz < spec.omega_hz_min) or np.any(omega_hz > spec.omega_hz_max):
        raise ValueError(f"omega values must be in [{spec.omega_hz_min}, {spec.omega_hz_max}] Hz")
    return arr.copy()


def clip_action_to_spec(action: Sequence[float] | np.ndarray, spec: ActionSpec = DEFAULT_ACTION_SPEC) -> np.ndarray:
    """Return a finite action clipped to the paper action bounds."""

    arr = _as_action_array(action, spec)
    clipped = arr.copy()
    clipped[spec.mu_slice] = np.clip(clipped[spec.mu_slice], spec.mu_min, spec.mu_max)
    clipped[spec.omega_slice] = np.clip(
        clipped[spec.omega_slice],
        spec.omega_hz_min,
        spec.omega_hz_max,
    )
    return clipped


def split_action(
    action: Sequence[float] | np.ndarray,
    spec: ActionSpec = DEFAULT_ACTION_SPEC,
) -> tuple[np.ndarray, np.ndarray]:
    """Return `(mu, omega_hz)` arrays, each ordered as [FR, FL, HR, HL]."""

    arr = validate_action(action, spec)
    return arr[spec.mu_slice].copy(), arr[spec.omega_slice].copy()


def omega_hz_to_rad_per_sec(omega_hz: Sequence[float] | np.ndarray) -> np.ndarray:
    return np.asarray(omega_hz, dtype=float) * (2.0 * math.pi)


def nominal_action(mu: float = 1.2, omega_hz: float = 2.0) -> np.ndarray:
    return validate_action(np.array([mu, mu, mu, mu, omega_hz, omega_hz, omega_hz, omega_hz], dtype=float))
