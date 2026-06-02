#!/usr/bin/env python3
"""Child process for AppLauncher-bootstrapped RSL-RL config discovery."""

from __future__ import annotations

import argparse
from datetime import datetime
import importlib.metadata
import json
import os
from pathlib import Path
import sys
import time
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.trainer_env.registration import (  # noqa: E402
    TRAINER_ENV_REGISTRATION,
    register_allgaits_go2_trainer_env,
)


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", default=TRAINER_ENV_REGISTRATION.task_id)
    parser.add_argument("--agent-entry-point-key", default="rsl_rl_cfg_entry_point")
    parser.add_argument("--output-json", type=Path, required=True)
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    return parser


def _version(package: str) -> str | None:
    try:
        return importlib.metadata.version(package)
    except Exception:
        return None


def _build_discovery_payload(args: argparse.Namespace) -> dict[str, Any]:
    import gymnasium as gym
    import isaaclab_rl  # noqa: F401
    import rsl_rl  # noqa: F401
    from isaaclab_tasks.utils.parse_cfg import load_cfg_from_registry

    register_allgaits_go2_trainer_env()
    spec = gym.spec(args.task)
    kwargs = dict(spec.kwargs or {})
    env_cfg = load_cfg_from_registry(args.task, "env_cfg_entry_point")
    agent_cfg = load_cfg_from_registry(args.task, args.agent_entry_point_key)
    env_num_envs = int(env_cfg.scene.num_envs)
    env_device = str(env_cfg.sim.device)
    agent_max_iterations = int(agent_cfg.max_iterations)
    agent_device = str(agent_cfg.device)
    obs_groups = dict(agent_cfg.obs_groups)
    return {
        "task_id": args.task,
        "gym_spec_available": spec is not None,
        "gym_spec_kwargs": kwargs,
        "env_cfg_entry_point": kwargs.get("env_cfg_entry_point"),
        "rsl_rl_cfg_entry_point": kwargs.get(args.agent_entry_point_key),
        "rsl_rl_importable": True,
        "rsl_rl_lib_version": _version("rsl-rl-lib"),
        "isaaclab_rl_importable": True,
        "env_cfg_imported": True,
        "env_cfg_class": type(env_cfg).__name__,
        "env_cfg_num_envs": env_num_envs,
        "env_cfg_device": env_device,
        "agent_cfg_imported": True,
        "agent_cfg_available": True,
        "agent_cfg_class": type(agent_cfg).__name__,
        "agent_cfg_max_iterations": agent_max_iterations,
        "agent_cfg_device": agent_device,
        "agent_cfg_obs_groups": obs_groups,
        "num_envs_hard_limit_ok": env_num_envs == 1,
        "max_iterations_hard_limit_ok": agent_max_iterations <= 1,
        "device_cpu": env_device == "cpu" and agent_device == "cpu",
        "obs_groups_valid": obs_groups == {"policy": ["policy"], "critic": ["policy"]},
    }


def main() -> int:
    started = time.monotonic()
    parser = _parser()
    args = parser.parse_args()
    from isaaclab.app import AppLauncher

    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "task_id": args.task,
        "stage": "start",
        "app_created": False,
        "close_called": False,
        "close_returned": False,
        "child_json_written_before_close": False,
        "status": "unknown",
        "errors": [],
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
        "runner_created": False,
        "env_instantiated": False,
        "elapsed_sec": 0.0,
    }
    _write_json(args.output_json, payload)
    simulation_app = None
    try:
        payload["stage"] = "before_applauncher"
        _write_json(args.output_json, payload)
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        payload["app_created"] = True
        payload["stage"] = "after_applauncher_before_cfg_load"
        _write_json(args.output_json, payload)
        discovery = _build_discovery_payload(args)
        payload.update(discovery)
        required = [
            "rsl_rl_importable",
            "isaaclab_rl_importable",
            "gym_spec_available",
            "env_cfg_imported",
            "agent_cfg_available",
            "num_envs_hard_limit_ok",
            "max_iterations_hard_limit_ok",
            "device_cpu",
            "obs_groups_valid",
        ]
        payload["status"] = "passed" if all(bool(payload.get(key)) for key in required) else "failed"
        payload["stage"] = "after_cfg_load_before_close"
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
        return 0 if payload["status"] == "passed" else 1
    except Exception as exc:
        payload["stage"] = "exception"
        payload["status"] = "failed"
        payload["exception_type"] = type(exc).__name__
        payload["exception_message"] = str(exc)
        payload["errors"].append(f"{type(exc).__name__}: {exc}")
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
