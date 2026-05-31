#!/usr/bin/env python3
"""Run P6.3 AllGaits-Go2 commanded reset/step smoke in an isolated child."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import signal
import subprocess
import time
from typing import Any


def _read_json(path: Path) -> dict[str, Any] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _leftover_child_absent() -> bool:
    proc = subprocess.run(
        ["pgrep", "-fa", "run_allgaits_go2_commanded_step_child.py"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    lines = [line for line in proc.stdout.splitlines() if "run_allgaits_go2_commanded_step_parent.py" not in line]
    return len(lines) == 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isaaclab-root", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--workspace-root", type=Path, required=True)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--mode", choices=("neutral_hold", "tiny_perturbation", "commanded_single_gait", "commanded_all_gaits_snapshot"), required=True)
    parser.add_argument("--target-plan", type=Path)
    parser.add_argument("--num-steps", type=int, default=5)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--timeout-sec", type=float, default=600.0)
    parser.add_argument("--kill-grace-sec", type=float, default=30.0)
    parser.add_argument("--close-wait-sec", type=float, default=20.0)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _child_paths(output_json: Path, workspace_root: Path, mode: str) -> tuple[Path, Path]:
    child_json = output_json.with_name(f"{mode}_child_result.json")
    child_log = workspace_root / f"logs/p6_3/{mode}_child.log"
    return child_json, child_log


def _sync_from_child(payload: dict[str, Any], child_payload: dict[str, Any] | None) -> None:
    if not child_payload:
        return
    payload["child_json_written"] = True
    for key in (
        "asset_spawn_success",
        "reset_success",
        "joint_order_validated",
        "joint_limits_validated",
        "command_applied",
        "step_count_completed",
        "mode",
        "gait_name",
        "all_gaits_attempted",
        "max_delta",
        "blend_alpha",
        "close_called",
        "close_returned",
        "exception_type",
        "exception_message",
        "last_stage",
        "stage_results",
    ):
        if key in child_payload:
            payload[key] = child_payload.get(key)


def _classification(mode: str, child_payload: dict[str, Any] | None, payload: dict[str, Any]) -> str:
    if not child_payload:
        return "unknown"
    if child_payload.get("asset_spawn_attempted") and not child_payload.get("asset_spawn_success"):
        return "runtime_failed"
    if child_payload.get("asset_spawn_success") and not child_payload.get("reset_success"):
        return "runtime_failed"
    if child_payload.get("reset_success") and not child_payload.get("joint_order_validated"):
        return "blocked_by_joint_order"
    if child_payload.get("joint_order_validated") and not child_payload.get("joint_limits_validated"):
        return "blocked_by_safety_limits"
    if not child_payload.get("command_applied"):
        return "runtime_failed"
    if int(child_payload.get("step_count_completed") or 0) < 1:
        return "runtime_failed"
    if not payload.get("leftover_process_absent"):
        return "cleanup_failed"
    if child_payload.get("command_applied") and (payload.get("child_exited") or payload.get("parent_terminated_child")):
        return f"{mode}_passed_controlled_termination"
    return "unknown"


def main() -> int:
    args = build_parser().parse_args()
    started = time.monotonic()
    child_json, child_log = _child_paths(args.output_json, args.workspace_root, args.mode)
    child_log.parent.mkdir(parents=True, exist_ok=True)
    if child_json.exists():
        child_json.unlink()

    cmd = [
        str(args.isaaclab_root / "isaaclab.sh"),
        "-p",
        str(args.repo_root / "scripts/run_allgaits_go2_commanded_step_child.py"),
        "--headless",
        "--usd-path",
        str(args.usd_path),
        "--prim-path",
        args.prim_path,
        "--mode",
        args.mode,
        "--num-steps",
        str(args.num_steps),
        "--dt",
        str(args.dt),
        "--output-json",
        str(child_json),
    ]
    if args.target_plan:
        cmd.extend(["--target-plan", str(args.target_plan)])

    env = os.environ.copy()
    env.update(
        {
            "OMNI_KIT_ACCEPT_EULA": "YES",
            "ALLGAITS_WORKSPACE_ROOT": str(args.workspace_root),
            "CANONICAL_WORKSPACE_ROOT": str(args.workspace_root),
            "NORMALIZED_GO2_URDF": str(args.workspace_root / "external/assets/go2_urdf/normalized/go2_description_normalized.urdf"),
            "PYTHONUNBUFFERED": "1",
        }
    )
    payload: dict[str, Any] = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "child_started": False,
        "child_json_written": False,
        "child_exited": False,
        "child_exit_code": None,
        "parent_terminated_child": False,
        "leftover_process_absent": False,
        "final_classification": "unknown",
        "mode": args.mode,
        "requested_num_steps": args.num_steps,
        "usd_path": str(args.usd_path),
        "prim_path": args.prim_path,
        "target_plan": str(args.target_plan) if args.target_plan else None,
        "child_command": cmd,
        "child_json": str(child_json),
        "child_log": str(child_log),
        "training_run": False,
        "official_training_stack_smoke": False,
        "micro_training": False,
        "real_robot_control": False,
        "torque_control": False,
        "performance_claim": False,
        "convergence_claim": False,
    }
    _write_json(args.output_json, payload)

    with child_log.open("w", encoding="utf-8") as log_handle:
        proc = subprocess.Popen(
            cmd,
            cwd=str(args.isaaclab_root),
            env=env,
            stdout=log_handle,
            stderr=subprocess.STDOUT,
            text=True,
            start_new_session=True,
        )
        payload["child_started"] = True
        payload["child_pid"] = proc.pid
        _write_json(args.output_json, payload)

        deadline = time.monotonic() + args.timeout_sec
        child_payload: dict[str, Any] | None = None
        while time.monotonic() < deadline:
            code = proc.poll()
            child_payload = _read_json(child_json)
            if child_payload:
                _sync_from_child(payload, child_payload)
                _write_json(args.output_json, payload)
                if child_payload.get("child_json_written_before_close"):
                    break
            if code is not None:
                break
            time.sleep(0.5)

        close_deadline = time.monotonic() + args.close_wait_sec
        while proc.poll() is None and time.monotonic() < close_deadline:
            time.sleep(0.5)

        if proc.poll() is None:
            payload["parent_terminated_child"] = True
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
            kill_deadline = time.monotonic() + args.kill_grace_sec
            while proc.poll() is None and time.monotonic() < kill_deadline:
                time.sleep(0.5)
            if proc.poll() is None:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                proc.wait(timeout=10)
        else:
            payload["child_exited"] = True

        payload["child_exit_code"] = proc.poll()

    if payload["child_exit_code"] is not None:
        payload["child_exited"] = True
    child_payload = _read_json(child_json)
    _sync_from_child(payload, child_payload)
    payload["leftover_process_absent"] = _leftover_child_absent()
    payload["elapsed_sec"] = round(time.monotonic() - started, 3)
    payload["final_classification"] = _classification(args.mode, child_payload, payload)
    _write_json(args.output_json, payload)
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0 if payload["final_classification"].endswith("_passed_controlled_termination") else 1


if __name__ == "__main__":
    raise SystemExit(main())
