"""Minimal CPG oscillator used for first-stage educational reproduction."""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np


@dataclass(frozen=True)
class CPGConfig:
    dt: float = 0.001
    alpha: float = 50.0
    coupling_weight: float = 10.0


class CPGOscillator:
    """Four-leg CPG with amplitude and phase states."""

    def __init__(
        self,
        phase_bias: np.ndarray,
        config: CPGConfig | None = None,
        r0: np.ndarray | None = None,
        theta0: np.ndarray | None = None,
    ) -> None:
        self.config = config or CPGConfig()
        self.phase_bias = np.asarray(phase_bias, dtype=float)
        if self.phase_bias.shape != (4, 4):
            raise ValueError("phase_bias must have shape (4, 4)")
        self.r = np.asarray(r0 if r0 is not None else np.ones(4), dtype=float)
        self.r_dot = np.zeros(4, dtype=float)
        self.theta = np.asarray(theta0 if theta0 is not None else np.zeros(4), dtype=float)

    def state(self) -> dict[str, np.ndarray]:
        return {"r": self.r.copy(), "r_dot": self.r_dot.copy(), "theta": self.theta.copy()}

    def _derivatives(
        self,
        r: np.ndarray,
        r_dot: np.ndarray,
        theta: np.ndarray,
        mu: np.ndarray,
        omega: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        alpha = self.config.alpha
        r_ddot = alpha * ((alpha / 4.0) * (mu - r) - r_dot)
        theta_dot = omega.astype(float).copy()
        for i in range(4):
            coupling = 0.0
            for j in range(4):
                if i == j:
                    continue
                coupling += r[j] * self.config.coupling_weight * math.sin(
                    theta[j] - theta[i] - self.phase_bias[i, j]
                )
            theta_dot[i] += coupling
        return r_dot, r_ddot, theta_dot

    def step(self, mu: np.ndarray, omega: np.ndarray, method: str = "rk4") -> dict[str, np.ndarray]:
        mu = np.asarray(mu, dtype=float)
        omega = np.asarray(omega, dtype=float)
        if mu.shape != (4,) or omega.shape != (4,):
            raise ValueError("mu and omega must each have shape (4,)")
        if method == "euler":
            dr, dv, dtheta = self._derivatives(self.r, self.r_dot, self.theta, mu, omega)
            self.r = self.r + self.config.dt * dr
            self.r_dot = self.r_dot + self.config.dt * dv
            self.theta = self.theta + self.config.dt * dtheta
        elif method == "rk4":
            self._rk4_step(mu, omega)
        else:
            raise ValueError("method must be 'euler' or 'rk4'")
        self.theta = np.mod(self.theta, 2.0 * math.pi)
        return self.state()

    def _rk4_step(self, mu: np.ndarray, omega: np.ndarray) -> None:
        dt = self.config.dt
        y0 = (self.r, self.r_dot, self.theta)

        def add(y: tuple[np.ndarray, np.ndarray, np.ndarray], k, scale: float):
            return tuple(part + scale * inc for part, inc in zip(y, k))

        k1 = self._derivatives(*y0, mu, omega)
        k2 = self._derivatives(*add(y0, k1, dt / 2.0), mu, omega)
        k3 = self._derivatives(*add(y0, k2, dt / 2.0), mu, omega)
        k4 = self._derivatives(*add(y0, k3, dt), mu, omega)
        self.r = self.r + dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6.0
        self.r_dot = self.r_dot + dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6.0
        self.theta = self.theta + dt * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]) / 6.0


def simulate(
    phase_bias: np.ndarray,
    seconds: float = 2.0,
    dt: float = 0.001,
    mu: np.ndarray | None = None,
    omega: np.ndarray | None = None,
    method: str = "rk4",
) -> dict[str, np.ndarray]:
    steps = int(round(seconds / dt))
    oscillator = CPGOscillator(phase_bias, CPGConfig(dt=dt))
    mu = np.asarray(mu if mu is not None else np.ones(4), dtype=float)
    omega = np.asarray(omega if omega is not None else np.full(4, 2.0 * math.pi * 2.0), dtype=float)
    t = np.arange(steps + 1, dtype=float) * dt
    r = np.zeros((steps + 1, 4), dtype=float)
    theta = np.zeros((steps + 1, 4), dtype=float)
    r[0] = oscillator.r
    theta[0] = oscillator.theta
    for idx in range(1, steps + 1):
        state = oscillator.step(mu, omega, method=method)
        r[idx] = state["r"]
        theta[idx] = state["theta"]
    return {"t": t, "r": r, "theta": theta}
