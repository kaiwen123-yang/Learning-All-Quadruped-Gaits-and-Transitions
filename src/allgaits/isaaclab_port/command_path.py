"""High-level offline AllGaits action-to-command dry-run orchestration."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

import numpy as np

from .action_to_joint_targets import ActionToJointTargetsResult, action_to_joint_targets
from .kinematics import Go2KinematicModel
from .pd_command import DEFAULT_PD_COMMAND_SPEC, PDCommandSpec, preview_pd_torque
from .safety_limits import CommandSafetyConfig, nominal_pose_control_order
from .style_params import SAFE_DRYRUN_STYLE, StyleParams


@dataclass(frozen=True)
class CommandPathDryRunReport:
    joint_targets: ActionToJointTargetsResult
    pd_spec: PDCommandSpec
    pd_preview_max_abs_tau: float
    command_path_ready_offline: bool
    sends_joint_commands: bool = False
    sends_torque_commands: bool = False
    imports_isaac_runtime: bool = False
    launches_training: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "joint_targets": self.joint_targets.to_dict(),
            "pd_spec": self.pd_spec.to_dict(),
            "pd_preview_max_abs_tau": self.pd_preview_max_abs_tau,
            "command_path_ready_offline": self.command_path_ready_offline,
            "sends_joint_commands": self.sends_joint_commands,
            "sends_torque_commands": self.sends_torque_commands,
            "imports_isaac_runtime": self.imports_isaac_runtime,
            "launches_training": self.launches_training,
        }


def run_command_path_dryrun(
    gait_name: str,
    action: Sequence[float] | np.ndarray | None = None,
    *,
    style: StyleParams = SAFE_DRYRUN_STYLE,
    model: Go2KinematicModel | None = None,
    safety_config: CommandSafetyConfig = CommandSafetyConfig(),
    pd_spec: PDCommandSpec = DEFAULT_PD_COMMAND_SPEC,
) -> CommandPathDryRunReport:
    targets = action_to_joint_targets(
        gait_name,
        action,
        style=style,
        model=model,
        safety_config=safety_config,
    )
    nominal = nominal_pose_control_order()
    preview = preview_pd_torque(targets.q_des_go2_control_order, nominal, spec=pd_spec)
    return CommandPathDryRunReport(
        joint_targets=targets,
        pd_spec=pd_spec,
        pd_preview_max_abs_tau=float(np.max(np.abs(preview))) if preview.size else 0.0,
        command_path_ready_offline=targets.success and not pd_spec.sends_torque_commands,
    )
