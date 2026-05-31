#!/usr/bin/env python3
"""Child process for CPU-only Go2 USD asset spawn/reset/step smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import time
from typing import Any


class ResultWriter:
    def __init__(self, output_json: Path) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "usd_path": None,
            "prim_path": None,
            "asset_spawn_attempted": False,
            "asset_spawn_success": False,
            "reset_attempted": False,
            "reset_success": False,
            "step_attempted": False,
            "step_count_completed": 0,
            "child_json_written_before_close": False,
            "close_called": False,
            "close_returned": False,
            "exception_type": None,
            "exception_message": None,
            "stage_markers": [],
            "last_stage": "process_start",
            "elapsed_sec": 0.0,
            "training_run": False,
            "control_action_sent": False,
        }

    def write(self) -> None:
        self.payload["elapsed_sec"] = round(time.monotonic() - self.started, 3)
        self.output_json.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.output_json.with_name(f".{self.output_json.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(self.payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(self.output_json)

    def update(self, **values: Any) -> None:
        self.payload.update(values)
        self.write()

    def stage(self, stage: str, status: str = "entered") -> None:
        marker = {
            "stage": stage,
            "status": status,
            "elapsed_sec": round(time.monotonic() - self.started, 3),
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
        self.payload["stage_markers"].append(marker)
        self.payload["last_stage"] = stage
        self.write()
        print(f"[go2_asset_reset_step_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--num-steps", type=int, default=5)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def main() -> int:
    faulthandler.enable(all_threads=True)
    parser = build_parser()
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    args.num_steps = max(0, min(args.num_steps, 5))

    writer = ResultWriter(args.output_json)
    writer.update(usd_path=str(args.usd_path), prim_path=args.prim_path, requested_num_steps=args.num_steps, dt=args.dt)

    simulation_app = None
    try:
        writer.stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.stage("after_app_launcher")

        if not args.usd_path.exists():
            raise FileNotFoundError(f"Go2 USD not found: {args.usd_path}")

        writer.stage("before_sim_context")
        import isaaclab.sim as sim_utils
        from isaaclab.sim import SimulationCfg, SimulationContext

        sim = SimulationContext(SimulationCfg(dt=args.dt, device="cpu"))
        writer.stage("after_sim_context")

        writer.stage("before_asset_spawn")
        writer.update(asset_spawn_attempted=True)
        spawn_cfg = sim_utils.UsdFileCfg(usd_path=str(args.usd_path))
        prim = spawn_cfg.func(args.prim_path, spawn_cfg)
        asset_spawn_success = bool(prim.IsValid() and sim.stage.GetPrimAtPath(args.prim_path).IsValid())
        writer.update(asset_spawn_success=asset_spawn_success, spawned_prim_path=args.prim_path)
        writer.stage("after_asset_spawn")
        if not asset_spawn_success:
            raise RuntimeError(f"USD spawn returned an invalid Go2 prim at {args.prim_path}")

        writer.stage("before_reset")
        writer.update(reset_attempted=True)
        sim.reset()
        writer.update(reset_success=True)
        writer.stage("after_reset")

        writer.stage("before_step")
        writer.update(step_attempted=args.num_steps > 0)
        completed = 0
        for _ in range(args.num_steps):
            sim.step(render=False)
            completed += 1
            writer.update(step_count_completed=completed)
        writer.stage("after_step")
        writer.update(child_json_written_before_close=True)

        writer.stage("before_close")
        if simulation_app is not None:
            writer.update(close_called=True)
            simulation_app.close()
            writer.update(close_returned=True)
        writer.stage("after_close")
        return 0
    except Exception as exc:  # pragma: no cover - runtime diagnostics only
        writer.update(exception_type=type(exc).__name__, exception_message=str(exc))
        writer.stage("exception")
        raise


if __name__ == "__main__":
    raise SystemExit(main())
