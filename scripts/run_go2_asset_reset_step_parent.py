#!/usr/bin/env python3
"""Run Go2 USD asset reset/step smoke in an isolated child process group."""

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
        ["pgrep", "-fa", "run_go2_asset_reset_step_child.py"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    lines = [line for line in proc.stdout.splitlines() if "run_go2_asset_reset_step_parent.py" not in line]
    return len(lines) == 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isaaclab-root", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--workspace-root", type=Path, required=True)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--num-steps", type=int, default=5)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--timeout-sec", type=float, default=600.0)
    parser.add_argument("--kill-grace-sec", type=float, default=30.0)
    parser.add_argument("--close-wait-sec", type=float, default=20.0)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _classification(child_payload: dict[str, Any] | None, payload: dict[str, Any]) -> str:
    if not child_payload:
        return "unknown"
    if child_payload.get("asset_spawn_attempted") and not child_payload.get("asset_spawn_success"):
        return "go2_asset_spawn_failed"
    if child_payload.get("asset_spawn_success") and not child_payload.get("reset_success"):
        return "go2_asset_reset_failed"
    if child_payload.get("reset_success") and int(child_payload.get("step_count_completed") or 0) < payload["requested_num_steps"]:
        return "go2_asset_step_failed"
    if not payload.get("leftover_process_absent"):
        return "cleanup_failed"
    if child_payload.get("asset_spawn_success") and child_payload.get("reset_success"):
        if child_payload.get("close_returned") and payload.get("child_exited"):
            return "go2_asset_reset_step_passed_clean_close"
        if payload.get("parent_terminated_child") or payload.get("child_exited"):
            return "go2_asset_reset_step_passed_controlled_termination"
    return "unknown"


def main() -> int:
    args = build_parser().parse_args()
    started = time.monotonic()
    requested_steps = max(0, min(args.num_steps, 5))
    child_json = args.output_json.with_name("go2_asset_reset_step_child_result.json")
    child_log = args.workspace_root / "logs/p5_p6/go2_asset_reset_step_child.log"
    child_log.parent.mkdir(parents=True, exist_ok=True)
    if child_json.exists():
        child_json.unlink()

    cmd = [
        str(args.isaaclab_root / "isaaclab.sh"),
        "-p",
        str(args.repo_root / "scripts/run_go2_asset_reset_step_child.py"),
        "--headless",
        "--usd-path",
        str(args.usd_path),
        "--prim-path",
        args.prim_path,
        "--num-steps",
        str(requested_steps),
        "--dt",
        str(args.dt),
        "--output-json",
        str(child_json),
    ]
    env = os.environ.copy()
    env.update(
        {
            "OMNI_KIT_ACCEPT_EULA": "YES",
            "ALLGAITS_WORKSPACE_ROOT": str(args.workspace_root),
            "CANONICAL_WORKSPACE_ROOT": str(args.workspace_root),
            "PYTHONUNBUFFERED": "1",
        }
    )
    payload: dict[str, Any] = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "child_started": False,
        "child_json_written": False,
        "asset_spawn_success": False,
        "reset_success": False,
        "step_count_completed": 0,
        "child_exited": False,
        "child_exit_code": None,
        "parent_terminated_child": False,
        "leftover_process_absent": False,
        "classification": "unknown",
        "requested_num_steps": requested_steps,
        "usd_path": str(args.usd_path),
        "prim_path": args.prim_path,
        "child_command": cmd,
        "child_json": str(child_json),
        "child_log": str(child_log),
        "training_run": False,
        "control_action_sent": False,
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
                payload["child_json_written"] = True
                payload["asset_spawn_success"] = bool(child_payload.get("asset_spawn_success"))
                payload["reset_success"] = bool(child_payload.get("reset_success"))
                payload["step_count_completed"] = int(child_payload.get("step_count_completed") or 0)
                payload["close_called"] = bool(child_payload.get("close_called"))
                payload["close_returned"] = bool(child_payload.get("close_returned"))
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
    if child_payload:
        payload["child_json_written"] = True
        payload["asset_spawn_success"] = bool(child_payload.get("asset_spawn_success"))
        payload["reset_success"] = bool(child_payload.get("reset_success"))
        payload["step_count_completed"] = int(child_payload.get("step_count_completed") or 0)
        payload["close_called"] = bool(child_payload.get("close_called"))
        payload["close_returned"] = bool(child_payload.get("close_returned"))
        payload["child_last_stage"] = child_payload.get("last_stage")
        payload["child_exception_type"] = child_payload.get("exception_type")
        payload["child_exception_message"] = child_payload.get("exception_message")
    payload["leftover_process_absent"] = _leftover_child_absent()
    payload["elapsed_sec"] = round(time.monotonic() - started, 3)
    payload["classification"] = _classification(child_payload, payload)
    _write_json(args.output_json, payload)
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0 if payload["classification"] in {
        "go2_asset_reset_step_passed_controlled_termination",
        "go2_asset_reset_step_passed_clean_close",
    } else 1


if __name__ == "__main__":
    raise SystemExit(main())
