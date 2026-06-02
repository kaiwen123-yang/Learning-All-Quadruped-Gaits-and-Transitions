#!/usr/bin/env python3
"""Child process for AppLauncher PXR visibility smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import sys
import time
from typing import Any


def _repo_src() -> Path:
    return Path(__file__).resolve().parents[1] / "src"


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def _probe_pxr() -> dict[str, Any]:
    result: dict[str, Any] = {
        "import_pxr": False,
        "import_Usd": False,
        "import_UsdGeom": False,
        "import_UsdPhysics": False,
        "import_PhysxSchema": False,
        "exception_type": None,
        "exception_message": None,
    }
    try:
        import pxr  # noqa: F401

        result["import_pxr"] = True
        result["pxr_file"] = getattr(pxr, "__file__", None)
        from pxr import Usd, UsdGeom  # noqa: F401

        result["import_Usd"] = True
        result["import_UsdGeom"] = True
        try:
            from pxr import UsdPhysics  # noqa: F401

            result["import_UsdPhysics"] = True
        except Exception as exc:
            result["UsdPhysics_exception_type"] = type(exc).__name__
            result["UsdPhysics_exception_message"] = str(exc)
        try:
            from pxr import PhysxSchema  # noqa: F401

            result["import_PhysxSchema"] = True
        except Exception as exc:
            result["PhysxSchema_exception_type"] = type(exc).__name__
            result["PhysxSchema_exception_message"] = str(exc)
    except Exception as exc:
        result["exception_type"] = type(exc).__name__
        result["exception_message"] = str(exc)
    return result


def _base_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--mode", choices=("direct_before_app", "after_applauncher"), required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def main() -> int:
    started = time.monotonic()
    base = _base_parser()
    prelim, _ = base.parse_known_args()
    parser = argparse.ArgumentParser(description=__doc__, parents=[base])
    app_launcher_cls = None
    if prelim.mode == "after_applauncher":
        from isaaclab.app import AppLauncher

        app_launcher_cls = AppLauncher
        AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    src = _repo_src()
    if str(src) not in sys.path:
        sys.path.insert(0, str(src))
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "mode": args.mode,
        "python": sys.executable,
        "sys_path_head_before": sys.path[:20],
        "pythonpath": os.environ.get("PYTHONPATH", ""),
        "ld_library_path": os.environ.get("LD_LIBRARY_PATH", ""),
        "stage": "start",
        "app_created": False,
        "close_called": False,
        "close_returned": False,
        "child_json_written_before_close": False,
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
        "real_robot_control": False,
        "probe": None,
        "elapsed_sec": 0.0,
    }
    _write_json(args.output_json, payload)
    simulation_app = None
    try:
        if args.mode == "direct_before_app":
            payload["stage"] = "before_direct_probe"
            payload["probe"] = _probe_pxr()
            payload["stage"] = "after_direct_probe"
            payload["child_json_written_before_close"] = True
            payload["elapsed_sec"] = round(time.monotonic() - started, 3)
            _write_json(args.output_json, payload)
            return 0

        payload["stage"] = "before_applauncher"
        _write_json(args.output_json, payload)
        assert app_launcher_cls is not None
        app_launcher = app_launcher_cls(args)
        simulation_app = app_launcher.app
        payload["app_created"] = True
        payload["stage"] = "after_applauncher"
        payload["sys_path_head_after_app"] = sys.path[:40]
        payload["probe"] = _probe_pxr()
        payload["child_json_written_before_close"] = True
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        payload["stage"] = "before_close"
        payload["close_called"] = True
        _write_json(args.output_json, payload)
        simulation_app.close()
        payload["close_returned"] = True
        payload["stage"] = "after_close"
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        return 0
    except Exception as exc:
        payload["stage"] = "exception"
        payload["exception_type"] = type(exc).__name__
        payload["exception_message"] = str(exc)
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
