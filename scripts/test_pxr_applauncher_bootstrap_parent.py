#!/usr/bin/env python3
"""Parent wrapper for AppLauncher PXR visibility smoke."""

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
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _leftover_absent() -> bool:
    proc = subprocess.run(
        ["pgrep", "-fa", "test_pxr_applauncher_bootstrap_child.py"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    lines = [line for line in proc.stdout.splitlines() if "test_pxr_applauncher_bootstrap_parent.py" not in line]
    return len(lines) == 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isaaclab-root", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--mode", choices=("direct_before_app", "after_applauncher"), required=True)
    parser.add_argument("--timeout-sec", type=float, default=600.0)
    parser.add_argument("--kill-grace-sec", type=float, default=30.0)
    parser.add_argument("--close-wait-sec", type=float, default=20.0)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _classification(child: dict[str, Any] | None, parent: dict[str, Any]) -> str:
    if not child:
        return "child_json_missing"
    if child.get("exception_type"):
        return "child_exception"
    probe = child.get("probe") or {}
    pxr_ok = bool(probe.get("import_Usd") and probe.get("import_UsdGeom"))
    if child.get("mode") == "direct_before_app":
        return "pxr_available_before_app" if pxr_ok else "pxr_unavailable_before_app"
    if pxr_ok:
        if not parent.get("leftover_process_absent"):
            return "pxr_available_after_applauncher_cleanup_failed"
        if child.get("close_returned"):
            return "pxr_available_after_applauncher_close_returned"
        return "pxr_available_after_applauncher_controlled_termination"
    return "pxr_unavailable_even_after_applauncher"


def main() -> int:
    args = _parser().parse_args()
    started = time.monotonic()
    child_json = args.output_json.with_name(f"{args.output_json.stem}_child.json")
    child_log = args.output_json.with_suffix(".child.log")
    if child_json.exists():
        child_json.unlink()
    cmd = [
        str(args.isaaclab_root / "isaaclab.sh"),
        "-p",
        str(args.repo_root / "scripts/test_pxr_applauncher_bootstrap_child.py"),
        "--mode",
        args.mode,
        "--output-json",
        str(child_json),
    ]
    if args.mode == "after_applauncher":
        cmd.extend(["--headless", "--device", "cpu"])
    env = os.environ.copy()
    env.update(
        {
            "OMNI_KIT_ACCEPT_EULA": "YES",
            "ALLGAITS_WORKSPACE_ROOT": env.get("ALLGAITS_WORKSPACE_ROOT", "/home/kaiwen/allgaits_workspace"),
            "CANONICAL_WORKSPACE_ROOT": env.get(
                "CANONICAL_WORKSPACE_ROOT",
                "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions",
            ),
            "ISAACLAB_ROOT": str(args.isaaclab_root),
            "PYTHONUNBUFFERED": "1",
        }
    )
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "mode": args.mode,
        "child_started": False,
        "child_pid": None,
        "child_exited": False,
        "child_exit_code": None,
        "child_json_written": False,
        "parent_terminated_child": False,
        "leftover_process_absent": False,
        "classification": "unknown",
        "command": cmd,
        "child_json": str(child_json),
        "child_log": str(child_log),
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
    }
    _write_json(args.output_json, payload)
    child_log.parent.mkdir(parents=True, exist_ok=True)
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
            child_payload = _read_json(child_json)
            if child_payload:
                payload["child_json_written"] = True
                if child_payload.get("child_json_written_before_close"):
                    break
            if proc.poll() is not None:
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
    payload["child_exit_code"] = proc.poll()
    payload["child_exited"] = payload["child_exit_code"] is not None
    child_payload = _read_json(child_json)
    payload["child_json_written"] = child_payload is not None
    payload["child_payload"] = child_payload
    payload["leftover_process_absent"] = _leftover_absent()
    payload["elapsed_sec"] = round(time.monotonic() - started, 3)
    payload["classification"] = _classification(child_payload, payload)
    _write_json(args.output_json, payload)
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["child_json_written"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
