#!/usr/bin/env python3
"""Child CPU empty-scene smoke run launched through isaaclab.sh."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import platform
import sys
import time
from typing import Any


class ResultWriter:
    def __init__(self, output_json: Path, marker: str) -> None:
        self.output_json = output_json
        self.marker = marker
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "marker": marker,
            "success": False,
            "failure_type": "not_completed",
            "stages_completed": [],
            "last_stage": "process_start",
            "reset_success": False,
            "step_success": False,
            "step_count_completed": 0,
            "close_called": False,
            "close_returned": False,
            "elapsed_sec": 0.0,
            "sys_executable": sys.executable,
            "python_version": platform.python_version(),
            "sim_cfg_kwargs": {"dt": None, "device": "cpu"},
        }

    def write(self) -> None:
        self.output_json.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.output_json.with_name(f".{self.output_json.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(self.payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(self.output_json)

    def update(self, **values: Any) -> None:
        self.payload.update(values)
        self.payload["elapsed_sec"] = round(time.monotonic() - self.started, 3)
        self.write()

    def stage(self, stage: str, status: str = "entered") -> None:
        elapsed = round(time.monotonic() - self.started, 3)
        self.payload["last_stage"] = stage
        self.payload["elapsed_sec"] = elapsed
        self.payload["stages_completed"].append(
            {"stage": stage, "status": status, "elapsed_sec": elapsed, "timestamp": datetime.now().isoformat(timespec="seconds")}
        )
        self.write()
        print(f"[{self.marker}] [STAGE] {stage} {status} elapsed={elapsed}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--num-steps", type=int, default=20)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--heartbeat-sec", type=float, default=10.0)
    parser.add_argument("--marker", default="allgaits_cpu_child")
    return parser


def main() -> int:
    faulthandler.enable(all_threads=True)
    parser = build_parser()
    try:
        from isaaclab.app import AppLauncher

        AppLauncher.add_app_launcher_args(parser)
    except Exception:
        pass
    args = parser.parse_args()
    writer = ResultWriter(args.output_json, args.marker)
    writer.update(num_steps=args.num_steps, dt=args.dt, headless=getattr(args, "headless", None))
    simulation_app = None
    try:
        writer.stage("before_app_launcher_import")
        from isaaclab.app import AppLauncher

        writer.stage("after_app_launcher_import")
        writer.stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.stage("after_app_launcher")

        writer.stage("before_sim_imports")
        from isaaclab.sim import SimulationCfg, SimulationContext

        writer.stage("after_sim_imports")
        cfg_kwargs = {"dt": args.dt, "device": "cpu"}
        writer.update(sim_cfg_kwargs=cfg_kwargs)
        writer.stage("before_sim_context")
        sim = SimulationContext(SimulationCfg(**cfg_kwargs))
        writer.stage("after_sim_context")
        writer.stage("before_reset")
        sim.reset()
        writer.update(reset_success=True)
        writer.stage("after_reset")
        writer.stage("before_step")
        completed = 0
        for _ in range(args.num_steps):
            sim.step(render=False)
            completed += 1
            writer.update(step_count_completed=completed)
        writer.update(success=True, failure_type=None, step_success=completed >= args.num_steps)
        writer.stage("after_step")
        writer.stage("before_close")
        if simulation_app is not None:
            writer.update(close_called=True)
            simulation_app.close()
            writer.update(close_returned=True)
            writer.stage("after_close")
        return 0
    except Exception as exc:  # pragma: no cover - runtime-only diagnostics
        writer.update(success=False, failure_type="runtime_exception", exception_type=type(exc).__name__, exception_message=str(exc))
        writer.stage("exception")
        raise


if __name__ == "__main__":
    raise SystemExit(main())
