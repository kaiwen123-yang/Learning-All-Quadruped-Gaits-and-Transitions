#!/usr/bin/env python3
"""Dry-run the AllGaits CPG-to-Go2 adapter without Isaac Lab or training."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.gaits import gait_names, phase_bias_matrix
from allgaits.isaaclab_port.action_interface import nominal_action, split_action
from allgaits.isaaclab_port.cpg_bridge import run_cpg_dryrun, validate_bridge_static_contract
from allgaits.isaaclab_port.joint_order import (
    CONTROL_TO_NORMALIZED_URDF_INDICES,
    GO2_CONTROL_JOINT_ORDER,
    GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER,
    index_remap,
)
from allgaits.isaaclab_port.leg_mapping import ALLGAITS_TO_GO2_LEG_MAP, validate_leg_mapping
from allgaits.paths import workspace_subdir


def _write_markdown(path: Path, payload: dict[str, object]) -> None:
    lines = [
        "# AllGaits-Go2 CPG Adapter Dry-Run",
        "",
        f"- generated: {payload['generated']}",
        f"- status: {payload['status']}",
        f"- isaac_runtime_imported: {payload['isaac_runtime_imported']}",
        f"- training_run: {payload['training_run']}",
        f"- sends_joint_commands: {payload['sends_joint_commands']}",
        f"- leg_mapping: {payload['leg_mapping']}",
        f"- control_to_normalized_urdf_indices: {payload['control_to_normalized_urdf_indices']}",
        "",
        "## Gaits",
    ]
    for gait_name, summary in payload["gaits"].items():  # type: ignore[union-attr]
        lines.extend(
            [
                f"- {gait_name}: passed={summary['passed']}, "
                f"foot_trajectory_shape={summary['foot_trajectory_shape']}, "
                f"mu={summary['mu']}, omega_hz={summary['omega_hz']}",
            ]
        )
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "This dry-run validates only the pure CPG/action/mapping bridge. It does not import Isaac Lab,",
            "does not train, does not send joint commands, and does not claim locomotion quality or paper reproduction.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    generated = datetime.now().isoformat(timespec="seconds")
    report_dir = workspace_subdir("reports/p5_p6")
    json_path = report_dir / "allgaits_go2_cpg_adapter_dryrun.json"
    md_path = report_dir / "allgaits_go2_cpg_adapter_dryrun.md"

    validate_leg_mapping()
    validate_bridge_static_contract()
    action = nominal_action()
    mu, omega_hz = split_action(action)
    remap = index_remap(GO2_CONTROL_JOINT_ORDER, GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER)
    if remap != CONTROL_TO_NORMALIZED_URDF_INDICES:
        raise RuntimeError("Go2 control-to-URDF remap does not match expected static mapping")

    gait_payload: dict[str, dict[str, object]] = {}
    for gait_name in gait_names():
        phase = phase_bias_matrix(gait_name)
        if phase.shape != (4, 4):
            raise RuntimeError(f"{gait_name} phase matrix has shape {phase.shape}")
        summary = run_cpg_dryrun(gait_name, action=action, seconds=0.02)
        if summary.foot_trajectory_shape != (21, 4, 2):
            raise RuntimeError(f"{gait_name} unexpected foot trajectory shape {summary.foot_trajectory_shape}")
        if not np.isfinite(summary.final_r).all() or not np.isfinite(summary.final_theta).all():
            raise RuntimeError(f"{gait_name} produced non-finite CPG state")
        gait_payload[gait_name] = {
            "passed": True,
            "phase_matrix_shape": list(phase.shape),
            "mu": summary.mu,
            "omega_hz": summary.omega_hz,
            "final_r": summary.final_r,
            "final_theta": summary.final_theta,
            "foot_trajectory_shape": list(summary.foot_trajectory_shape),
            "foot_target_min": summary.foot_target_min,
            "foot_target_max": summary.foot_target_max,
        }

    payload: dict[str, object] = {
        "generated": generated,
        "status": "passed",
        "isaac_runtime_imported": False,
        "training_run": False,
        "sends_joint_commands": False,
        "action_interface": "a=[mu, omega] in R^8",
        "mu_range": [1.0, 2.0],
        "omega_hz_range": [0.0, 8.0],
        "sample_mu": mu.tolist(),
        "sample_omega_hz": omega_hz.tolist(),
        "leg_mapping": dict(ALLGAITS_TO_GO2_LEG_MAP),
        "go2_control_joint_order": list(GO2_CONTROL_JOINT_ORDER),
        "normalized_urdf_movable_joint_order": list(GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER),
        "control_to_normalized_urdf_indices": list(CONTROL_TO_NORMALIZED_URDF_INDICES),
        "gaits": gait_payload,
    }
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    _write_markdown(md_path, payload)
    print(f"dryrun_status={payload['status']}")
    print(f"json={json_path}")
    print(f"markdown={md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
