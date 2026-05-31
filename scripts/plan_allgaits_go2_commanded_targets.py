#!/usr/bin/env python3
"""Plan conservative P6.3 commanded Go2 joint targets without Isaac runtime."""

from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime
import json
import os
from pathlib import Path
import sys
from typing import Any

import numpy as np


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.gaits import gait_names
from allgaits.isaaclab_port.action_interface import nominal_action
from allgaits.isaaclab_port.action_to_joint_targets import action_to_joint_targets
from allgaits.isaaclab_port.joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, reorder_values
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.safety_limits import (
    CommandSafetyConfig,
    nominal_pose_control_order,
    validate_control_order_joint_targets,
)
from allgaits.isaaclab_port.style_params import SAFE_DRYRUN_STYLE


PREFERRED_SINGLE_GAIT = "trot"


def _workspace_root() -> Path:
    return Path(
        os.environ.get(
            "CANONICAL_WORKSPACE_ROOT",
            "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions",
        )
    )


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _write_markdown(path: Path, payload: dict[str, Any]) -> None:
    rows = []
    for item in payload["gaits"]:
        rows.append(
            "| {gait} | `{status}` | {raw:.9g} | {alpha:.6g} | {cmd:.9g} | `{limits}` |".format(
                gait=item["gait_name"],
                status=item["status"],
                raw=item["raw_max_delta_rad"],
                alpha=item["blend_alpha"],
                cmd=item["runtime_max_delta_rad"],
                limits=item["joint_limits_validated"],
            )
        )
    text = "\n".join(
        [
            "# P6.3 Commanded Target Plan",
            "",
            f"- generated: `{payload['generated']}`",
            f"- status: `{payload['status']}`",
            f"- selected_single_gait: `{payload['selected_single_gait']}`",
            f"- max_runtime_delta_rad: `{payload['max_runtime_delta_rad']}`",
            f"- all_9_gaits_planned: `{payload['all_9_gaits_planned']}`",
            f"- runtime_command_type: `{payload['runtime_command_type']}`",
            "",
            "## Gaits",
            "",
            "| Gait | Status | Raw max delta rad | Blend alpha | Runtime max delta rad | Joint limits |",
            "|---|---|---:|---:|---:|---|",
            *rows,
            "",
            "## Boundary",
            "",
            "This is an offline target planning step. It does not import Isaac Lab, start simulation, train, send real robot commands, or validate locomotion.",
            "",
        ]
    )
    path.write_text(text, encoding="utf-8")


def _blend_to_runtime_delta(
    q_neutral: np.ndarray,
    q_des: np.ndarray,
    max_runtime_delta: float,
) -> tuple[np.ndarray, float, float]:
    delta = q_des - q_neutral
    raw_max = float(np.max(np.abs(delta))) if delta.size else 0.0
    if raw_max <= max_runtime_delta or raw_max <= 0.0:
        return q_des.copy(), 1.0, raw_max
    alpha = (max_runtime_delta * 0.999) / raw_max
    return q_neutral + alpha * delta, float(alpha), raw_max


def _plan_one_gait(gait_name: str, *, max_runtime_delta: float) -> dict[str, Any]:
    model = load_go2_kinematic_model()
    action = nominal_action()
    q_neutral = np.asarray(nominal_pose_control_order(), dtype=float)
    offline_result = action_to_joint_targets(gait_name, action=action, model=model)
    q_des_control = np.asarray(offline_result.q_des_go2_control_order, dtype=float)
    q_cmd_control, alpha, raw_max_delta = _blend_to_runtime_delta(q_neutral, q_des_control, max_runtime_delta)
    runtime_safety = validate_control_order_joint_targets(
        q_cmd_control,
        model,
        reference=q_neutral,
        config=CommandSafetyConfig(max_target_delta_rad=max_runtime_delta),
    )
    runtime_max_delta = float(np.max(np.abs(q_cmd_control - q_neutral)))
    status = "passed" if offline_result.success and runtime_safety.success and runtime_max_delta <= max_runtime_delta else "failed"
    q_des_normalized = reorder_values(tuple(float(v) for v in q_des_control), CONTROL_TO_NORMALIZED_URDF_INDICES)
    q_cmd_normalized = reorder_values(tuple(float(v) for v in q_cmd_control), CONTROL_TO_NORMALIZED_URDF_INDICES)
    return {
        "gait_name": gait_name,
        "status": status,
        "action": [float(v) for v in action],
        "style_params": asdict(SAFE_DRYRUN_STYLE),
        "q_neutral_control_order": [float(v) for v in q_neutral],
        "q_des_internal_order": list(offline_result.q_des_allgaits_internal_order),
        "q_des_control_order": [float(v) for v in q_des_control],
        "q_des_urdf_order": list(q_des_normalized),
        "q_cmd_control_order": [float(v) for v in q_cmd_control],
        "q_cmd_urdf_order": list(q_cmd_normalized),
        "raw_max_delta_rad": raw_max_delta,
        "runtime_max_delta_rad": runtime_max_delta,
        "blend_alpha": alpha,
        "joint_limits_validated": runtime_safety.success,
        "runtime_safety": runtime_safety.to_dict(),
        "offline_success": offline_result.success,
        "offline_messages": list(offline_result.messages),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-runtime-delta", type=float, default=0.03)
    parser.add_argument(
        "--output-json",
        type=Path,
        default=_workspace_root() / "reports/p6_3/commanded_target_plan.json",
    )
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.max_runtime_delta <= 0.0 or args.max_runtime_delta > 0.03:
        raise ValueError("P6.3 max runtime delta must be in (0, 0.03] rad")
    planned = [_plan_one_gait(gait, max_runtime_delta=args.max_runtime_delta) for gait in gait_names()]
    passed = [item for item in planned if item["status"] == "passed"]
    selected = None
    if any(item["gait_name"] == PREFERRED_SINGLE_GAIT and item["status"] == "passed" for item in planned):
        selected = PREFERRED_SINGLE_GAIT
    elif passed:
        selected = min(passed, key=lambda item: item["runtime_max_delta_rad"])["gait_name"]
    status = "passed" if selected is not None and len(passed) == len(planned) else "failed"
    payload = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "max_runtime_delta_rad": args.max_runtime_delta,
        "blend_policy": "q_cmd = q_neutral + alpha * (q_des - q_neutral), alpha=min(1, max_runtime_delta/raw_max_delta)",
        "selected_single_gait": selected,
        "preferred_single_gait": PREFERRED_SINGLE_GAIT,
        "all_9_gaits_planned": len(planned) == 9,
        "gaits_passed": len(passed),
        "gaits_failed": len(planned) - len(passed),
        "runtime_command_type": "joint_position_target",
        "training_run": False,
        "official_training_stack_smoke": False,
        "micro_training": False,
        "real_robot_control": False,
        "torque_control": False,
        "imports_isaac_runtime": False,
        "gaits": planned,
    }
    _write_json(args.output_json, payload)
    _write_markdown(args.output_json.with_suffix(".md"), payload)
    print(f"status={payload['status']}")
    print(f"selected_single_gait={payload['selected_single_gait']}")
    print(f"gaits_passed={payload['gaits_passed']}")
    print(f"json={args.output_json}")
    print(f"markdown={args.output_json.with_suffix('.md')}")
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
