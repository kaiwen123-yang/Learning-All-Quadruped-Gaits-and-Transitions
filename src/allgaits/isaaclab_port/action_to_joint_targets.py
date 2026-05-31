"""Offline bridge from AllGaits CPG actions to conservative Go2 joint targets."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Sequence

import numpy as np

from allgaits.cpg import CPGConfig, CPGOscillator
from allgaits.gaits import gait_names, phase_bias_matrix
from allgaits.pattern_formation import foot_trajectory

from .action_interface import nominal_action, omega_hz_to_rad_per_sec, split_action
from .ik_solver import IKResult, solve_leg_ik
from .joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, GO2_CONTROL_JOINT_ORDER, reorder_values
from .kinematics import Go2KinematicModel, chain_fk, load_go2_kinematic_model
from .leg_mapping import ALLGAITS_LEG_ORDER, ALLGAITS_TO_GO2_LEG_MAP
from .safety_limits import (
    CommandSafetyConfig,
    CommandSafetyResult,
    NOMINAL_LEG_Q,
    clamp_foot_delta,
    nominal_pose_control_order,
    validate_control_order_joint_targets,
)
from .style_params import SAFE_DRYRUN_STYLE, StyleParams, validate_style_params


@dataclass(frozen=True)
class LegJointTargetReport:
    allgaits_leg: str
    go2_leg: str
    nominal_foot_base: tuple[float, float, float]
    pattern_delta_xz: tuple[float, float]
    applied_foot_delta_base: tuple[float, float, float]
    foot_delta_clamped: bool
    ik: IKResult

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["ik"] = self.ik.to_dict()
        return data


@dataclass(frozen=True)
class ActionToJointTargetsResult:
    gait_name: str
    success: bool
    q_des_allgaits_internal_order: tuple[float, ...]
    q_des_go2_control_order: tuple[float, ...]
    q_des_normalized_urdf_order: tuple[float, ...]
    leg_reports: tuple[LegJointTargetReport, ...]
    safety: CommandSafetyResult
    messages: tuple[str, ...]
    sends_joint_commands: bool = False
    imports_isaac_runtime: bool = False
    launches_training: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "gait_name": self.gait_name,
            "success": self.success,
            "q_des_allgaits_internal_order": list(self.q_des_allgaits_internal_order),
            "q_des_go2_control_order": list(self.q_des_go2_control_order),
            "q_des_normalized_urdf_order": list(self.q_des_normalized_urdf_order),
            "leg_reports": [report.to_dict() for report in self.leg_reports],
            "safety": self.safety.to_dict(),
            "messages": list(self.messages),
            "sends_joint_commands": self.sends_joint_commands,
            "imports_isaac_runtime": self.imports_isaac_runtime,
            "launches_training": self.launches_training,
        }


def normalize_gait_name(name: str) -> str:
    key = name.strip().lower().replace(" ", "_")
    aliases = {"transverse_gallop": "transverse_gallop", "rotary_gallop": "rotary_gallop"}
    key = aliases.get(key, key)
    if key not in gait_names():
        raise ValueError(f"unknown gait: {name}")
    return key


def _simulate_pattern(
    gait_name: str,
    action: Sequence[float] | np.ndarray,
    style: StyleParams,
    *,
    seconds: float,
    dt: float,
    method: str,
) -> np.ndarray:
    mu, omega_hz = split_action(action)
    oscillator = CPGOscillator(phase_bias_matrix(gait_name), CPGConfig(dt=dt))
    omega_rad = omega_hz_to_rad_per_sec(omega_hz)
    steps = max(1, int(round(seconds / dt)))
    r_hist = np.zeros((steps + 1, 4), dtype=float)
    theta_hist = np.zeros((steps + 1, 4), dtype=float)
    r_hist[0] = oscillator.r
    theta_hist[0] = oscillator.theta
    for index in range(1, steps + 1):
        state = oscillator.step(mu, omega_rad, method=method)
        r_hist[index] = state["r"]
        theta_hist[index] = state["theta"]
    return foot_trajectory(r_hist, theta_hist, style.to_pattern_config())


def action_to_joint_targets(
    gait_name: str,
    action: Sequence[float] | np.ndarray | None = None,
    *,
    style: StyleParams = SAFE_DRYRUN_STYLE,
    model: Go2KinematicModel | None = None,
    seconds: float = 0.05,
    dt: float = 0.001,
    safety_config: CommandSafetyConfig = CommandSafetyConfig(),
    ik_residual_tolerance: float = 1e-5,
    method: str = "rk4",
) -> ActionToJointTargetsResult:
    """Run a bounded offline CPG -> foot offset -> IK -> joint target check.

    Pattern formation currently supplies sagittal ``[x, z]`` trajectory values.
    P6.2 maps only the small change over the dry-run window onto a nominal Go2
    foot position and keeps lateral position fixed.  This is a command-path
    validation smoke, not a validated walking controller.
    """

    gait_key = normalize_gait_name(gait_name)
    validate_style_params(style)
    active_model = model or load_go2_kinematic_model()
    active_action = action if action is not None else nominal_action()
    pattern_targets = _simulate_pattern(gait_key, active_action, style, seconds=seconds, dt=dt, method=method)
    messages: list[str] = []
    q_by_go2_leg: dict[str, tuple[float, float, float]] = {}
    leg_reports: list[LegJointTargetReport] = []
    for leg_index, allgaits_leg in enumerate(ALLGAITS_LEG_ORDER):
        go2_leg = ALLGAITS_TO_GO2_LEG_MAP[allgaits_leg]
        nominal_q = np.asarray(NOMINAL_LEG_Q, dtype=float)
        nominal_foot = chain_fk(active_model, go2_leg, nominal_q)
        start_xz = pattern_targets[0, leg_index]
        final_xz = pattern_targets[-1, leg_index]
        pattern_delta = final_xz - start_xz
        raw_delta = np.array([pattern_delta[0], 0.0, pattern_delta[1]], dtype=float)
        applied_delta, delta_clamped = clamp_foot_delta(raw_delta, safety_config)
        if delta_clamped:
            messages.append(f"{allgaits_leg}->{go2_leg} foot delta clamped to safety radius")
        ik = solve_leg_ik(
            active_model,
            go2_leg,
            nominal_foot + applied_delta,
            nominal_q,
            residual_tolerance=ik_residual_tolerance,
            project_to_limits=True,
        )
        if not ik.success:
            messages.append(f"{allgaits_leg}->{go2_leg} IK failed: {ik.message}, residual={ik.residual_norm:.6g}")
        q_by_go2_leg[go2_leg] = ik.q
        leg_reports.append(
            LegJointTargetReport(
                allgaits_leg=allgaits_leg,
                go2_leg=go2_leg,
                nominal_foot_base=tuple(float(v) for v in nominal_foot),
                pattern_delta_xz=(float(pattern_delta[0]), float(pattern_delta[1])),
                applied_foot_delta_base=tuple(float(v) for v in applied_delta),
                foot_delta_clamped=delta_clamped,
                ik=ik,
            )
        )

    q_control = tuple(value for leg in ("FR", "FL", "RR", "RL") for value in q_by_go2_leg[leg])
    q_internal = tuple(
        value for allgaits_leg in ALLGAITS_LEG_ORDER for value in q_by_go2_leg[ALLGAITS_TO_GO2_LEG_MAP[allgaits_leg]]
    )
    q_normalized = reorder_values(q_control, CONTROL_TO_NORMALIZED_URDF_INDICES)
    safety = validate_control_order_joint_targets(
        q_control,
        active_model,
        reference=nominal_pose_control_order(),
        config=safety_config,
    )
    if not safety.success:
        messages.extend(safety.violations)
    order_ok = len(q_control) == len(GO2_CONTROL_JOINT_ORDER)
    success = order_ok and safety.success and all(report.ik.success for report in leg_reports)
    return ActionToJointTargetsResult(
        gait_name=gait_key,
        success=success,
        q_des_allgaits_internal_order=q_internal,
        q_des_go2_control_order=q_control,
        q_des_normalized_urdf_order=q_normalized,
        leg_reports=tuple(leg_reports),
        safety=safety,
        messages=tuple(messages),
    )
