"""Dry-run bridge from AllGaits CPG actions to foot trajectory summaries."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Sequence

import numpy as np

from allgaits.cpg import CPGConfig, CPGOscillator
from allgaits.gaits import gait_names, phase_bias_matrix
from allgaits.pattern_formation import foot_trajectory

from .action_interface import nominal_action, omega_hz_to_rad_per_sec, split_action
from .joint_order import GO2_CONTROL_JOINT_ORDER, internal_to_urdf_joint_names
from .leg_mapping import ALLGAITS_LEG_ORDER, ALLGAITS_TO_GO2_LEG_MAP
from .style_params import SAFE_DRYRUN_STYLE, StyleParams, validate_style_params


@dataclass(frozen=True)
class CPGDryRunSummary:
    gait_name: str
    seconds: float
    dt: float
    steps: int
    leg_order: tuple[str, str, str, str]
    leg_mapping: dict[str, str]
    joint_order: tuple[str, ...]
    mu: list[float]
    omega_hz: list[float]
    final_r: list[float]
    final_r_dot: list[float]
    final_theta: list[float]
    foot_trajectory_shape: tuple[int, int, int]
    foot_target_min: list[float]
    foot_target_max: list[float]
    sends_joint_commands: bool = False
    imports_isaac_runtime: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def available_gaits() -> list[str]:
    return gait_names()


def run_cpg_dryrun(
    gait_name: str,
    action: Sequence[float] | np.ndarray | None = None,
    seconds: float = 0.05,
    dt: float = 0.001,
    style: StyleParams = SAFE_DRYRUN_STYLE,
    method: str = "rk4",
) -> CPGDryRunSummary:
    if gait_name not in available_gaits():
        raise ValueError(f"unknown gait: {gait_name}")
    if seconds <= 0.0:
        raise ValueError("seconds must be positive")
    if dt <= 0.0:
        raise ValueError("dt must be positive")
    validate_style_params(style)

    mu, omega_hz = split_action(action if action is not None else nominal_action())
    oscillator = CPGOscillator(phase_bias_matrix(gait_name), CPGConfig(dt=dt))
    omega_rad = omega_hz_to_rad_per_sec(omega_hz)
    steps = max(1, int(round(seconds / dt)))
    r_hist = np.zeros((steps + 1, 4), dtype=float)
    theta_hist = np.zeros((steps + 1, 4), dtype=float)
    r_hist[0] = oscillator.r
    theta_hist[0] = oscillator.theta
    state = oscillator.state()
    for index in range(1, steps + 1):
        state = oscillator.step(mu, omega_rad, method=method)
        r_hist[index] = state["r"]
        theta_hist[index] = state["theta"]

    foot_targets = foot_trajectory(r_hist, theta_hist, style.to_pattern_config())
    flat_targets = foot_targets.reshape(-1, 2)
    return CPGDryRunSummary(
        gait_name=gait_name,
        seconds=seconds,
        dt=dt,
        steps=steps,
        leg_order=ALLGAITS_LEG_ORDER,
        leg_mapping=dict(ALLGAITS_TO_GO2_LEG_MAP),
        joint_order=internal_to_urdf_joint_names(),
        mu=mu.round(8).tolist(),
        omega_hz=omega_hz.round(8).tolist(),
        final_r=state["r"].round(8).tolist(),
        final_r_dot=state["r_dot"].round(8).tolist(),
        final_theta=state["theta"].round(8).tolist(),
        foot_trajectory_shape=tuple(int(dim) for dim in foot_targets.shape),
        foot_target_min=flat_targets.min(axis=0).round(8).tolist(),
        foot_target_max=flat_targets.max(axis=0).round(8).tolist(),
        sends_joint_commands=False,
        imports_isaac_runtime=False,
    )


def validate_bridge_static_contract() -> None:
    if internal_to_urdf_joint_names() != GO2_CONTROL_JOINT_ORDER:
        raise ValueError("AllGaits internal joint mapping does not match Go2 control joint order")
