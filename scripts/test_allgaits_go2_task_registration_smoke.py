#!/usr/bin/env python3
"""Static AllGaits-Go2 task-registration smoke test."""

from __future__ import annotations

from datetime import datetime
import argparse
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.action_interface import DEFAULT_ACTION_SPEC
from allgaits.isaaclab_port.go2_asset_config import GO2_ASSET_CONFIG
from allgaits.isaaclab_port.runtime_policy import RUNTIME_POLICY
from allgaits.isaaclab_port.smoke_env_spec import SMOKE_ENV_SPEC, reset_step_decision
from allgaits.isaaclab_port.task_config import TASK_CONFIG, TASK_ID
from allgaits.isaaclab_port.task_registration import REGISTRATION_SPEC, registration_payload
from allgaits.paths import workspace_subdir


def run_static_smoke() -> dict[str, object]:
    if TASK_ID != "AllGaits-Go2-Smoke-v0":
        raise RuntimeError(f"unexpected task id: {TASK_ID}")
    if DEFAULT_ACTION_SPEC.action_dim != 8:
        raise RuntimeError("action spec must remain R^8")
    if TASK_CONFIG.command_path_ready:
        raise RuntimeError("command path must not be marked ready without IK/PD gate")
    if TASK_CONFIG.training_allowed:
        raise RuntimeError("training must not be allowed for static smoke task")
    if TASK_CONFIG.reset_step_smoke_allowed:
        raise RuntimeError("commanded reset/step must stay disabled until command path exists")
    payload = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed",
        "mode": "static-only",
        "task_id": TASK_ID,
        "registration": registration_payload(),
        "asset": GO2_ASSET_CONFIG.to_dict(),
        "smoke_env_spec": SMOKE_ENV_SPEC.to_dict(),
        "runtime_policy": RUNTIME_POLICY.to_dict(),
        "reset_step_decision": reset_step_decision(),
        "imports_isaac_runtime": False,
        "calls_gym_make": False,
        "launches_training": False,
        "sends_joint_commands": False,
        "no_ik_pd_command_path": True,
    }
    return payload


def write_reports(payload: dict[str, object]) -> None:
    report_dir = workspace_subdir("reports/p6_1")
    json_path = report_dir / "allgaits_go2_task_registration_static_smoke.json"
    md_path = report_dir / "allgaits_go2_task_registration_static_smoke.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    md_path.write_text(
        "\n".join(
            [
                "# AllGaits-Go2 Task Registration Static Smoke",
                "",
                f"- generated: {payload['generated']}",
                f"- status: {payload['status']}",
                f"- task_id: {payload['task_id']}",
                f"- mode: {payload['mode']}",
                f"- imports_isaac_runtime: {payload['imports_isaac_runtime']}",
                f"- calls_gym_make: {payload['calls_gym_make']}",
                f"- launches_training: {payload['launches_training']}",
                f"- sends_joint_commands: {payload['sends_joint_commands']}",
                f"- no_ik_pd_command_path: {payload['no_ik_pd_command_path']}",
                "",
                "This validates static metadata only. It does not register a runnable Isaac Lab environment, call `gym.make`, reset, step, train, or command Go2 joints.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static-only", action="store_true", help="run import-safe static checks")
    parser.add_argument("--runtime-check", action="store_true", help="reserved; not allowed until runtime task gate exists")
    args = parser.parse_args()
    if args.runtime_check:
        raise SystemExit("runtime-check is blocked until task registration and IK/PD command path are validated")
    if not args.static_only:
        raise SystemExit("use --static-only")
    payload = run_static_smoke()
    write_reports(payload)
    print(json.dumps(payload, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
