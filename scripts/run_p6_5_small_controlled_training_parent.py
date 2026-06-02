#!/usr/bin/env python3
"""Parent wrapper for P6.5 1-env/1-iteration training loop smoke."""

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
        ["pgrep", "-fa", "run_p6_5_small_controlled_training_child.py"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    lines = [line for line in proc.stdout.splitlines() if "run_p6_5_small_controlled_training_parent.py" not in line]
    return len(lines) == 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--isaaclab-root", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--workspace-root", type=Path, required=True)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--task", default="AllGaits-Go2-RL-Smoke-v0")
    parser.add_argument("--num-envs", type=int, default=1)
    parser.add_argument("--max-iterations", type=int, default=1)
    parser.add_argument("--gait", default="trot")
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--timeout-sec", type=float, default=1800.0)
    parser.add_argument("--kill-grace-sec", type=float, default=30.0)
    parser.add_argument("--close-wait-sec", type=float, default=20.0)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _classify(child: dict[str, Any] | None, payload: dict[str, Any]) -> str:
    if not child:
        return "p6_5_training_loop_timeout" if payload.get("parent_terminated_child") else "unknown"
    if child.get("exception_type"):
        return "p6_5_training_loop_failed_runtime"
    if child.get("training_loop_started") and child.get("training_loop_exited") and payload.get("leftover_process_absent"):
        return "p6_5_training_loop_started_and_exited"
    if child.get("training_loop_started") and not child.get("training_loop_exited"):
        return "p6_5_training_loop_timeout" if payload.get("parent_terminated_child") else "p6_5_training_loop_failed_runtime"
    return "p6_5_training_loop_failed_runtime"


def main() -> int:
    args = _parser().parse_args()
    started = time.monotonic()
    if args.num_envs != 1 or args.max_iterations != 1:
        raise ValueError("P6.5 parent refuses anything except num_envs=1 and max_iterations=1")
    run_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = args.workspace_root / "runs/training_smoke" / f"p6_5_{run_stamp}"
    checkpoint_dir = args.workspace_root / "checkpoints/training_smoke" / f"p6_5_{run_stamp}"
    child_json = args.output_json.with_name(f"{args.output_json.stem}_child.json")
    child_log = args.workspace_root / "logs/training_smoke/p6_5_small_controlled_training_smoke_child.log"
    if child_json.exists():
        child_json.unlink()
    cmd = [
        str(args.isaaclab_root / "isaaclab.sh"),
        "-p",
        str(args.repo_root / "scripts/run_p6_5_small_controlled_training_child.py"),
        "--task",
        args.task,
        "--usd-path",
        str(args.usd_path),
        "--log-dir",
        str(log_dir),
        "--checkpoint-dir",
        str(checkpoint_dir),
        "--output-json",
        str(child_json),
        "--num-envs",
        str(args.num_envs),
        "--max-iterations",
        str(args.max_iterations),
        "--gait",
        args.gait,
        "--dt",
        str(args.dt),
        "--headless",
        "--device",
        "cpu",
    ]
    env = os.environ.copy()
    env.update(
        {
            "OMNI_KIT_ACCEPT_EULA": "YES",
            "ALLGAITS_WORKSPACE_ROOT": "/home/kaiwen/allgaits_workspace",
            "CANONICAL_WORKSPACE_ROOT": str(args.workspace_root),
            "ISAACLAB_ROOT": str(args.isaaclab_root),
            "GO2_USD_PATH": str(args.usd_path),
            "ALLGAITS_GO2_USD_PATH": str(args.usd_path),
            "PYTHONUNBUFFERED": "1",
        }
    )
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "task_id": args.task,
        "training_type": "small_controlled_smoke",
        "num_envs": args.num_envs,
        "max_iterations": args.max_iterations,
        "timeout_sec": args.timeout_sec,
        "device": "cpu",
        "headless": True,
        "log_dir": str(log_dir),
        "checkpoint_dir": str(checkpoint_dir),
        "child_started": False,
        "child_json_written": False,
        "child_exit_code": None,
        "parent_terminated_child": False,
        "leftover_process_absent": False,
        "result": "unknown",
        "command": cmd,
        "child_json": str(child_json),
        "child_log": str(child_log),
        "allgaits_reproduction_claim": False,
        "paper_result_claim": False,
        "performance_claim": False,
        "convergence_claim": False,
        "gait_learning_claim": False,
        "COT_claim": False,
        "safe_to_deploy_real_robot": False,
        "strict_reproduction": False,
        "real_robot_control": False,
        "video_recorded": False,
        "online_wandb": False,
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
    child_payload = _read_json(child_json)
    payload["child_payload"] = child_payload
    payload["child_json_written"] = child_payload is not None
    payload["child_exit_code"] = proc.poll()
    payload["leftover_process_absent"] = _leftover_absent()
    if child_payload:
        for key in (
            "training_loop_started",
            "training_loop_exited",
            "optimizer_run",
            "ppo_update_run",
            "checkpoint_created",
            "checkpoint_files",
            "moved_checkpoints",
            "env_created",
            "runner_created",
            "close_called",
            "close_returned",
            "exception_type",
            "exception_message",
        ):
            if key in child_payload:
                payload[key] = child_payload[key]
    payload["elapsed_sec"] = round(time.monotonic() - started, 3)
    payload["result"] = _classify(child_payload, payload)
    _write_json(args.output_json, payload)
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["result"] == "p6_5_training_loop_started_and_exited" else 1


if __name__ == "__main__":
    raise SystemExit(main())
