"""Conservative offline IK for Go2 leg command-path validation."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Sequence

import numpy as np

from .kinematics import Go2KinematicModel, JointLimit, chain_fk, leg_joint_limits


@dataclass(frozen=True)
class IKResult:
    leg: str
    success: bool
    q: tuple[float, float, float]
    target: tuple[float, float, float]
    achieved: tuple[float, float, float]
    residual_norm: float
    iterations: int
    limit_projected: bool
    message: str

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def _as_leg_q(values: Sequence[float]) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    if arr.shape != (3,):
        raise ValueError("leg q must have shape (3,)")
    if not np.all(np.isfinite(arr)):
        raise ValueError("leg q must contain only finite values")
    return arr


def _as_target(values: Sequence[float]) -> np.ndarray:
    arr = np.asarray(values, dtype=float)
    if arr.shape != (3,):
        raise ValueError("target_foot_pos must have shape (3,)")
    if not np.all(np.isfinite(arr)):
        raise ValueError("target_foot_pos must contain only finite values")
    return arr


def _limit_arrays(limits: Sequence[JointLimit]) -> tuple[np.ndarray, np.ndarray]:
    lower = np.array([limit.lower for limit in limits], dtype=float)
    upper = np.array([limit.upper for limit in limits], dtype=float)
    if np.any(lower >= upper):
        raise ValueError("joint limits must satisfy lower < upper")
    return lower, upper


def finite_difference_jacobian(
    model: Go2KinematicModel,
    leg: str,
    q: Sequence[float],
    *,
    epsilon: float = 1e-5,
) -> np.ndarray:
    q_arr = _as_leg_q(q)
    base = chain_fk(model, leg, q_arr)
    jac = np.zeros((3, 3), dtype=float)
    for index in range(3):
        perturbed = q_arr.copy()
        perturbed[index] += epsilon
        jac[:, index] = (chain_fk(model, leg, perturbed) - base) / epsilon
    return jac


def solve_leg_ik(
    model: Go2KinematicModel,
    leg: str,
    target_foot_pos: Sequence[float],
    q_seed: Sequence[float],
    limits: Sequence[JointLimit] | None = None,
    *,
    residual_tolerance: float = 1e-6,
    max_iterations: int = 80,
    damping: float = 1e-3,
    max_step_norm: float = 0.2,
    project_to_limits: bool = True,
) -> IKResult:
    """Solve a 3-DOF leg IK target with damped least squares.

    Limit projection is explicit and reported through ``limit_projected``.  This
    keeps the offline smoke fail-closed without hiding hard-limit interaction.
    """

    target = _as_target(target_foot_pos)
    q = _as_leg_q(q_seed).copy()
    active_limits = tuple(limits) if limits is not None else leg_joint_limits(model, leg)
    lower, upper = _limit_arrays(active_limits)
    limit_projected = False
    if project_to_limits:
        projected = np.clip(q, lower, upper)
        limit_projected = bool(np.any(projected != q))
        q = projected
    elif np.any(q < lower) or np.any(q > upper):
        achieved = chain_fk(model, leg, q)
        return IKResult(
            leg=leg,
            success=False,
            q=tuple(float(v) for v in q),
            target=tuple(float(v) for v in target),
            achieved=tuple(float(v) for v in achieved),
            residual_norm=float(np.linalg.norm(target - achieved)),
            iterations=0,
            limit_projected=False,
            message="seed_outside_limits",
        )

    message = "max_iterations_reached"
    residual = float("inf")
    achieved = chain_fk(model, leg, q)
    for iteration in range(max_iterations + 1):
        achieved = chain_fk(model, leg, q)
        error = target - achieved
        residual = float(np.linalg.norm(error))
        if residual <= residual_tolerance:
            message = "converged"
            return IKResult(
                leg=leg,
                success=True,
                q=tuple(float(v) for v in q),
                target=tuple(float(v) for v in target),
                achieved=tuple(float(v) for v in achieved),
                residual_norm=residual,
                iterations=iteration,
                limit_projected=limit_projected,
                message=message,
            )
        jac = finite_difference_jacobian(model, leg, q)
        lhs = jac @ jac.T + (damping**2) * np.eye(3, dtype=float)
        dq = jac.T @ np.linalg.solve(lhs, error)
        dq_norm = float(np.linalg.norm(dq))
        if dq_norm > max_step_norm:
            dq = dq * (max_step_norm / dq_norm)
        q_next = q + dq
        if project_to_limits:
            projected = np.clip(q_next, lower, upper)
            limit_projected = limit_projected or bool(np.any(projected != q_next))
            q_next = projected
        elif np.any(q_next < lower) or np.any(q_next > upper):
            message = "step_would_violate_limits"
            break
        if np.allclose(q_next, q, atol=1e-12, rtol=0.0):
            message = "stalled"
            break
        q = q_next

    achieved = chain_fk(model, leg, q)
    residual = float(np.linalg.norm(target - achieved))
    return IKResult(
        leg=leg,
        success=False,
        q=tuple(float(v) for v in q),
        target=tuple(float(v) for v in target),
        achieved=tuple(float(v) for v in achieved),
        residual_norm=residual,
        iterations=max_iterations,
        limit_projected=limit_projected,
        message=message,
    )
