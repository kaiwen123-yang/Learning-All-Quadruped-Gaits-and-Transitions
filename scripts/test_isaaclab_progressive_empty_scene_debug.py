#!/usr/bin/env python3
"""Progressively isolate Isaac Lab empty-scene startup, reset, step, and close."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import platform
import sys
import threading
import time
import traceback


MODES = ("app_launcher_only", "sim_context_only", "reset_only", "one_step", "twenty_step")
ENV_KEYS = (
    "OMNI_KIT_ACCEPT_EULA",
    "ALLGAITS_WORKSPACE_ROOT",
    "CANONICAL_WORKSPACE_ROOT",
    "PYTHONUNBUFFERED",
    "CUDA_VISIBLE_DEVICES",
)


class ProgressiveResult:
    """Small state holder that writes partial JSON before every blocking stage."""

    def __init__(self, output_json: Path | None, mode: str) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.lock = threading.Lock()
        self.payload: dict[str, object] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "mode": mode,
            "success": False,
            "failure_type": "not_completed",
            "stages_completed": [],
            "last_stage": "process_start",
            "exception_type": None,
            "exception_message": None,
            "reset_success": False,
            "step_count_completed": 0,
            "close_called": False,
            "close_returned": False,
            "elapsed_sec": 0.0,
            "sys_executable": sys.executable,
            "python_version": platform.python_version(),
            "env_vars_summary": {key: os.environ.get(key) for key in ENV_KEYS},
        }

    def elapsed(self) -> float:
        return round(time.monotonic() - self.started, 3)

    def update(self, **values: object) -> None:
        with self.lock:
            self.payload.update(values)
            self.payload["elapsed_sec"] = self.elapsed()
            self.write_partial_result_locked()

    def mark_stage(self, stage: str, status: str = "entered", extra: dict[str, object] | None = None) -> None:
        record = {
            "stage": stage,
            "status": status,
            "elapsed_sec": self.elapsed(),
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
        if extra:
            record["extra"] = extra
        with self.lock:
            self.payload["last_stage"] = stage
            self.payload["elapsed_sec"] = self.elapsed()
            stages = self.payload["stages_completed"]
            assert isinstance(stages, list)
            stages.append(record)
            print(f"[STAGE] {stage} {status} elapsed={record['elapsed_sec']}", flush=True)
            self.write_partial_result_locked()

    def heartbeat(self) -> None:
        with self.lock:
            self.payload["elapsed_sec"] = self.elapsed()
            last_stage = self.payload.get("last_stage")
            stages = self.payload["stages_completed"]
            assert isinstance(stages, list)
            stages.append(
                {
                    "stage": str(last_stage),
                    "status": "heartbeat",
                    "elapsed_sec": self.elapsed(),
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                }
            )
            print(f"[HEARTBEAT] last_stage={last_stage} elapsed={self.payload['elapsed_sec']}", flush=True)
            self.write_partial_result_locked()

    def write_partial_result_locked(self) -> None:
        if self.output_json is None:
            return
        try:
            self.output_json.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.output_json.with_name(f".{self.output_json.name}.{os.getpid()}.tmp")
            tmp.write_text(json.dumps(self.payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            tmp.replace(self.output_json)
        except Exception as exc:  # pragma: no cover - only for filesystem failures
            print(f"[WARN] write_partial_result failed: {exc!r}", flush=True)


def write_partial_result(result: ProgressiveResult, stage: str, status: str = "entered") -> None:
    result.mark_stage(stage, status)


def _preparse(argv: list[str]) -> tuple[Path | None, str, float]:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--output-json")
    parser.add_argument("--mode", choices=MODES, default="unknown")
    parser.add_argument("--heartbeat-sec", type=float, default=10.0)
    args, _ = parser.parse_known_args(argv)
    return (Path(args.output_json).expanduser() if args.output_json else None, args.mode, args.heartbeat_sec)


def _build_parser(AppLauncher: object) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Progressive Isaac Lab empty-scene runtime isolation.")
    parser.add_argument("--mode", choices=MODES, required=True)
    parser.add_argument("--num_steps", type=int, default=20)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--heartbeat-sec", type=float, default=10.0)
    AppLauncher.add_app_launcher_args(parser)
    return parser


def _start_heartbeat(result: ProgressiveResult, heartbeat_sec: float) -> tuple[threading.Event, threading.Thread]:
    stop_event = threading.Event()

    def run() -> None:
        while not stop_event.wait(max(heartbeat_sec, 0.5)):
            result.heartbeat()

    thread = threading.Thread(target=run, name="progressive-empty-scene-heartbeat", daemon=True)
    thread.start()
    return stop_event, thread


def _classify_exception(last_stage: object) -> str:
    stage = str(last_stage)
    if "app_launcher" in stage:
        return "app_launcher_runtime_failed"
    if "sim_imports" in stage or "sim_context" in stage:
        return "sim_context_runtime_failed"
    if "reset" in stage:
        return "reset_runtime_failed"
    if "step" in stage:
        return "step_runtime_failed"
    if "close" in stage:
        return "close_runtime_failed"
    return "unknown_runtime_failed"


def main(argv: list[str] | None = None) -> int:
    faulthandler.enable(all_threads=True)
    argv = list(sys.argv[1:] if argv is None else argv)
    output_json, mode, heartbeat_sec = _preparse(argv)
    result = ProgressiveResult(output_json, mode)
    stop_event, heartbeat_thread = _start_heartbeat(result, heartbeat_sec)
    simulation_app = None
    work_completed = False

    result.mark_stage("process_start", "entered")
    if output_json is None:
        result.update(failure_type="missing_output_json")
        print("[ERROR] --output-json is required", flush=True)
        stop_event.set()
        heartbeat_thread.join(timeout=2)
        return 2

    try:
        result.mark_stage("before_app_launcher_import")
        from isaaclab.app import AppLauncher

        result.mark_stage("after_app_launcher_import")
        parser = _build_parser(AppLauncher)
        args = parser.parse_args(argv)
        result.update(mode=args.mode)
        if args.num_steps < 0:
            raise ValueError("--num_steps must be non-negative")
        if args.dt <= 0:
            raise ValueError("--dt must be positive")

        result.mark_stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        result.mark_stage("after_app_launcher")

        if args.mode == "app_launcher_only":
            work_completed = True
            return_code = 0
            return return_code

        result.mark_stage("before_sim_imports")
        from isaaclab.sim import SimulationCfg, SimulationContext

        result.mark_stage("after_sim_imports")
        result.mark_stage("before_sim_context")
        sim = SimulationContext(SimulationCfg(dt=args.dt))
        result.mark_stage("after_sim_context")

        if args.mode == "sim_context_only":
            work_completed = True
            return 0

        result.mark_stage("before_reset")
        sim.reset()
        result.update(reset_success=True)
        result.mark_stage("after_reset")

        if args.mode == "reset_only":
            work_completed = True
            return 0

        steps = 1 if args.mode == "one_step" else args.num_steps
        result.mark_stage("before_step", extra={"steps": steps})
        for step_index in range(steps):
            sim.step(render=False)
            result.update(step_count_completed=step_index + 1)
            result.mark_stage("after_step", extra={"step_count_completed": step_index + 1})

        work_completed = True
        return 0
    except Exception as exc:
        result.update(
            success=False,
            failure_type=_classify_exception(result.payload.get("last_stage")),
            exception_type=type(exc).__name__,
            exception_message=str(exc),
            exception_traceback=traceback.format_exc(),
        )
        result.mark_stage("exception", "raised")
        print(f"[EXCEPTION] {type(exc).__name__}: {exc}", flush=True)
        return 1
    finally:
        result.mark_stage("finally_entered")
        if simulation_app is not None:
            try:
                result.mark_stage("before_close")
                if work_completed:
                    result.update(success=True, failure_type=None)
                result.update(close_called=True)
                simulation_app.close()
                result.update(close_returned=True)
                result.mark_stage("finally_close_called")
                result.mark_stage("after_close")
            except Exception as exc:  # pragma: no cover - depends on Isaac runtime
                result.update(
                    success=False,
                    failure_type="close_runtime_failed",
                    exception_type=type(exc).__name__,
                    exception_message=str(exc),
                    exception_traceback=traceback.format_exc(),
                )
                result.mark_stage("exception", "close_failed")
                print(f"[CLOSE_EXCEPTION] {type(exc).__name__}: {exc}", flush=True)
        if work_completed and bool(result.payload.get("close_called")):
            result.update(success=True, failure_type=None)
        elif work_completed and not bool(result.payload.get("close_called")):
            result.update(success=False, failure_type="close_not_called")
        stop_event.set()
        heartbeat_thread.join(timeout=2)


if __name__ == "__main__":
    raise SystemExit(main())
