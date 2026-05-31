#!/usr/bin/env python3
"""Run bounded Isaac Lab reset variants for empty-scene debugging."""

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


VARIANTS = (
    "default_reset",
    "default_reset_no_camera",
    "default_reset_no_render",
    "warmup_then_reset",
    "cpu_device_reset",
    "cuda_device_reset",
    "cpu_or_non_gpu_physics_pipeline_reset",
)
ENV_KEYS = (
    "OMNI_KIT_ACCEPT_EULA",
    "ALLGAITS_WORKSPACE_ROOT",
    "CANONICAL_WORKSPACE_ROOT",
    "PYTHONUNBUFFERED",
    "CUDA_VISIBLE_DEVICES",
)


class ResultWriter:
    def __init__(self, output_json: Path, variant: str) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.lock = threading.Lock()
        self.payload: dict[str, object] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "variant": variant,
            "supported": True,
            "success": False,
            "failure_type": "not_completed",
            "stages_completed": [],
            "last_stage": "process_start",
            "exception_type": None,
            "exception_message": None,
            "reset_success": False,
            "step_success": False,
            "step_count_completed": 0,
            "close_called": False,
            "close_returned": False,
            "elapsed_sec": 0.0,
            "sim_cfg_kwargs": {},
            "device_info": {},
            "warnings_hint": None,
            "sys_executable": sys.executable,
            "python_version": platform.python_version(),
            "env_vars_summary": {key: os.environ.get(key) for key in ENV_KEYS},
        }

    def elapsed(self) -> float:
        return round(time.monotonic() - self.started, 3)

    def write_partial_result(self) -> None:
        self.output_json.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.output_json.with_name(f".{self.output_json.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(self.payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(self.output_json)

    def update(self, **values: object) -> None:
        with self.lock:
            self.payload.update(values)
            self.payload["elapsed_sec"] = self.elapsed()
            self.write_partial_result()

    def mark(self, stage: str, status: str = "entered", extra: dict[str, object] | None = None) -> None:
        record: dict[str, object] = {
            "stage": stage,
            "status": status,
            "elapsed_sec": self.elapsed(),
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
        if extra:
            record["extra"] = extra
        with self.lock:
            stages = self.payload["stages_completed"]
            assert isinstance(stages, list)
            stages.append(record)
            self.payload["last_stage"] = stage
            self.payload["elapsed_sec"] = self.elapsed()
            print(f"[STAGE] {stage} {status} elapsed={record['elapsed_sec']}", flush=True)
            self.write_partial_result()

    def heartbeat(self) -> None:
        with self.lock:
            last_stage = self.payload["last_stage"]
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
            self.payload["elapsed_sec"] = self.elapsed()
            print(f"[HEARTBEAT] last_stage={last_stage} elapsed={self.payload['elapsed_sec']}", flush=True)
            self.write_partial_result()


def write_partial_result(writer: ResultWriter, stage: str, status: str = "entered") -> None:
    writer.mark(stage, status)


def _start_heartbeat(writer: ResultWriter, heartbeat_sec: float) -> tuple[threading.Event, threading.Thread]:
    stop = threading.Event()

    def run() -> None:
        while not stop.wait(max(heartbeat_sec, 0.5)):
            writer.heartbeat()

    thread = threading.Thread(target=run, name="reset-variant-heartbeat", daemon=True)
    thread.start()
    return stop, thread


def _preparse(argv: list[str]) -> tuple[str, Path | None]:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--variant", choices=VARIANTS, default="default_reset")
    parser.add_argument("--output-json")
    args, _ = parser.parse_known_args(argv)
    return args.variant, Path(args.output_json).expanduser() if args.output_json else None


def _build_parser(AppLauncher: object) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Isaac Lab empty-scene reset variant debugger.")
    parser.add_argument("--variant", choices=VARIANTS, required=True)
    parser.add_argument("--num_steps", type=int, default=1)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", required=True)
    parser.add_argument("--render", default="false", choices=["false", "true"])
    parser.add_argument("--heartbeat-sec", type=float, default=10.0)
    AppLauncher.add_app_launcher_args(parser)
    return parser


def _variant_cfg_kwargs(variant: str, dt: float) -> tuple[bool, dict[str, object], str | None]:
    if variant in {"default_reset", "default_reset_no_camera", "default_reset_no_render", "warmup_then_reset"}:
        return True, {"dt": dt}, None
    if variant == "cpu_device_reset":
        return True, {"dt": dt, "device": "cpu"}, None
    if variant == "cuda_device_reset":
        return True, {"dt": dt, "device": "cuda:0"}, None
    if variant == "cpu_or_non_gpu_physics_pipeline_reset":
        return True, {"dt": dt, "device": "cpu"}, "no direct use_gpu_pipeline/broadphase field; using SimulationCfg(device='cpu')"
    return False, {}, "unsupported variant"


def _classify(last_stage: object) -> str:
    stage = str(last_stage)
    if "app_launcher" in stage:
        return "app_launcher_runtime_failed"
    if "sim_context" in stage or "sim_imports" in stage:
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
    variant, output_json = _preparse(argv)
    if output_json is None:
        print("[ERROR] --output-json is required", flush=True)
        return 2
    writer = ResultWriter(output_json, variant)
    writer.mark("process_start")
    simulation_app = None
    stop_event: threading.Event | None = None
    heartbeat_thread: threading.Thread | None = None
    reset_completed = False
    step_completed = False

    supported, pre_kwargs, support_note = _variant_cfg_kwargs(variant, 0.01)
    if not supported:
        writer.update(
            supported=False,
            success=False,
            failure_type="skipped_unsupported_variant",
            sim_cfg_kwargs=pre_kwargs,
            warnings_hint=support_note,
        )
        writer.mark("unsupported_variant")
        return 0

    try:
        writer.mark("before_app_launcher_import")
        from isaaclab.app import AppLauncher

        writer.mark("after_app_launcher_import")
        parser = _build_parser(AppLauncher)
        args = parser.parse_args(argv)
        supported, cfg_kwargs, support_note = _variant_cfg_kwargs(args.variant, args.dt)
        writer.update(variant=args.variant, supported=supported, sim_cfg_kwargs=cfg_kwargs, warnings_hint=support_note)
        if not supported:
            writer.update(success=False, failure_type="skipped_unsupported_variant")
            writer.mark("unsupported_variant")
            return 0

        stop_event, heartbeat_thread = _start_heartbeat(writer, args.heartbeat_sec)
        writer.mark("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.mark("after_app_launcher")

        writer.mark("before_sim_imports")
        from isaaclab.sim import SimulationCfg, SimulationContext

        writer.mark("after_sim_imports")
        writer.mark("before_cfg", extra={"kwargs": cfg_kwargs})
        sim_cfg = SimulationCfg(**cfg_kwargs)
        writer.mark("after_cfg")
        writer.mark("before_sim_context")
        sim = SimulationContext(sim_cfg)
        writer.mark("after_sim_context")

        writer.update(
            device_info={
                "sim_cfg_device": getattr(sim_cfg, "device", None),
                "headless": bool(getattr(args, "headless", False)),
                "render": args.render,
            }
        )

        if args.variant == "warmup_then_reset":
            writer.mark("before_warmup")
            for _ in range(3):
                simulation_app.update()
            writer.mark("after_warmup")

        if args.variant not in {"default_reset_no_camera", "default_reset_no_render"}:
            writer.mark("before_camera")
            writer.mark("after_camera", "skipped_headless_isolation")

        writer.mark("before_reset")
        sim.reset()
        reset_completed = True
        writer.update(reset_success=True, success=True, failure_type=None)
        writer.mark("after_reset")

        if args.num_steps > 0:
            writer.mark("before_step", extra={"num_steps": args.num_steps})
            for step_idx in range(args.num_steps):
                sim.step(render=(args.render == "true"))
                writer.update(step_count_completed=step_idx + 1)
            step_completed = True
            writer.update(step_success=True, success=True, failure_type=None)
            writer.mark("after_step")
        return 0
    except Exception as exc:
        writer.update(
            success=False,
            failure_type=_classify(writer.payload.get("last_stage")),
            exception_type=type(exc).__name__,
            exception_message=str(exc),
            exception_traceback=traceback.format_exc(),
        )
        writer.mark("exception", "raised")
        print(f"[EXCEPTION] {type(exc).__name__}: {exc}", flush=True)
        return 1
    finally:
        writer.mark("finally_entered")
        if simulation_app is not None:
            try:
                writer.mark("before_close")
                if reset_completed:
                    writer.update(success=True, failure_type=None)
                if step_completed:
                    writer.update(step_success=True, success=True, failure_type=None)
                writer.update(close_called=True)
                simulation_app.close()
                writer.update(close_returned=True)
                writer.mark("finally_close_called")
                writer.mark("after_close")
            except Exception as exc:  # pragma: no cover - Isaac runtime specific
                writer.update(
                    failure_type="close_runtime_failed" if not reset_completed else writer.payload.get("failure_type"),
                    exception_type=type(exc).__name__,
                    exception_message=str(exc),
                    exception_traceback=traceback.format_exc(),
                )
                writer.mark("exception", "close_failed")
        if stop_event is not None:
            stop_event.set()
        if heartbeat_thread is not None:
            heartbeat_thread.join(timeout=2)


if __name__ == "__main__":
    raise SystemExit(main())
