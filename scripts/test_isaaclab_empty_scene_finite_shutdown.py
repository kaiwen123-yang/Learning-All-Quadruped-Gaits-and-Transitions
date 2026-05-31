#!/usr/bin/env python3
"""Run a bounded Isaac Lab empty-scene shutdown smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import platform
import sys
import time
import traceback


def _default_output_json() -> Path:
    workspace = (
        os.environ.get("CANONICAL_WORKSPACE_ROOT")
        or os.environ.get("ALLGAITS_WORKSPACE_ROOT")
        or os.environ.get("WORKSPACE_ROOT")
    )
    root = Path(workspace).expanduser() if workspace else Path.cwd()
    return root / "reports" / "isaaclab_finite_empty_scene_shutdown_result.json"


def _preparse_output_json(argv: list[str]) -> Path:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--output-json", default=str(_default_output_json()))
    args, _ = parser.parse_known_args(argv)
    return Path(args.output_json).expanduser()


def _torch_probe() -> dict[str, object]:
    payload: dict[str, object] = {"importable": False}
    try:
        import torch

        payload["importable"] = True
        payload["version"] = torch.__version__
        payload["cuda_version"] = torch.version.cuda
        payload["cuda_is_available"] = bool(torch.cuda.is_available())
        if torch.cuda.is_available():
            payload["cuda_device_name"] = torch.cuda.get_device_name(0)
            payload["cuda_device_capability"] = list(torch.cuda.get_device_capability(0))
    except Exception as exc:  # pragma: no cover - depends on runtime environment
        payload["error"] = repr(exc)
    return payload


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _classify_exception(stage: str) -> str:
    if stage in {"app_import", "app_launch", "sim_import"}:
        return "finite_empty_scene_import_failed"
    if stage == "reset":
        return "finite_empty_scene_reset_failed"
    if stage == "step":
        return "finite_empty_scene_step_failed"
    if stage == "close":
        return "finite_empty_scene_close_failed"
    return "finite_empty_scene_runtime_failed"


def _build_parser(app_launcher_cls: object) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Bounded Isaac Lab empty-scene shutdown smoke.")
    parser.add_argument("--num_steps", type=int, default=20)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--render", action="store_true", default=False)
    parser.add_argument("--output-json", default=str(_default_output_json()))
    app_launcher_cls.add_app_launcher_args(parser)
    return parser


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    output_json = _preparse_output_json(argv)
    started = time.monotonic()
    generated = datetime.now().isoformat(timespec="seconds")
    simulation_app = None
    close_called = False
    close_exception: dict[str, str] | None = None
    stage = "app_import"
    payload: dict[str, object] = {
        "generated": generated,
        "status": "failed",
        "failure_type": None,
        "sys_executable": sys.executable,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "torch": _torch_probe(),
        "headless": None,
        "num_steps": None,
        "dt": None,
        "render": None,
        "reset_success": False,
        "step_count_completed": 0,
        "close_called": False,
        "exception": None,
        "elapsed_sec": None,
    }

    try:
        from isaaclab.app import AppLauncher

        parser = _build_parser(AppLauncher)
        args = parser.parse_args(argv)
        output_json = Path(args.output_json).expanduser()
        payload.update(
            {
                "headless": bool(getattr(args, "headless", False)),
                "num_steps": int(args.num_steps),
                "dt": float(args.dt),
                "render": bool(args.render),
            }
        )
        if args.num_steps < 0:
            raise ValueError("--num_steps must be non-negative")
        if args.dt <= 0:
            raise ValueError("--dt must be positive")

        stage = "app_launch"
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        payload["app_launcher_created"] = True

        stage = "sim_import"
        from isaaclab.sim import SimulationCfg, SimulationContext

        stage = "sim_context"
        sim_cfg = SimulationCfg(dt=args.dt)
        sim = SimulationContext(sim_cfg)
        payload["simulation_context_created"] = True

        if not bool(getattr(args, "headless", False)):
            try:
                sim.set_camera_view([2.5, 2.5, 2.5], [0.0, 0.0, 0.0])
                payload["camera_view_set"] = True
            except Exception as exc:  # pragma: no cover - runtime-specific nonfatal path
                payload["camera_view_set"] = False
                payload["camera_view_warning"] = repr(exc)
        else:
            payload["camera_view_set"] = False
            payload["camera_view_reason"] = "skipped_in_headless"

        stage = "reset"
        sim.reset()
        payload["reset_success"] = True
        print("[INFO]: Finite empty-scene setup complete.")

        stage = "step"
        for step_index in range(args.num_steps):
            sim.step(render=args.render)
            payload["step_count_completed"] = step_index + 1

        payload["status"] = "passed"
        payload["failure_type"] = None
    except Exception as exc:
        payload["status"] = "failed"
        payload["failure_type"] = _classify_exception(stage)
        payload["exception"] = {
            "stage": stage,
            "type": type(exc).__name__,
            "message": str(exc),
            "traceback": traceback.format_exc(),
        }
    finally:
        if simulation_app is not None:
            try:
                stage = "close"
                simulation_app.close()
                close_called = True
            except Exception as exc:  # pragma: no cover - runtime-specific failure path
                close_exception = {
                    "type": type(exc).__name__,
                    "message": str(exc),
                    "traceback": traceback.format_exc(),
                }
        payload["close_called"] = close_called
        if close_exception is not None:
            payload["status"] = "failed"
            payload["failure_type"] = "finite_empty_scene_close_failed"
            payload["close_exception"] = close_exception
        if payload["status"] == "passed" and not close_called:
            payload["status"] = "failed"
            payload["failure_type"] = "finite_empty_scene_close_failed"
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(output_json, payload)

    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
