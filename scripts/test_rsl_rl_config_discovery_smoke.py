#!/usr/bin/env python3
"""RSL-RL task/config discovery smoke without training or PPO update."""

from __future__ import annotations

from datetime import datetime
import importlib
import importlib.metadata
import json
import os
from pathlib import Path
import sys
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.trainer_env.registration import (
    TRAINER_ENV_REGISTRATION,
    register_allgaits_go2_trainer_env,
)
from allgaits.isaaclab_port.trainer_env.rsl_rl_config import build_rsl_rl_config_payload


def _workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT") or os.environ.get("CANONICAL_WORKSPACE_ROOT") or REPO_ROOT)


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _import_entry_point(entry_point: str) -> object:
    module_name, attr = entry_point.split(":", 1)
    module = importlib.import_module(module_name)
    return getattr(module, attr)


def build_payload() -> dict[str, Any]:
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "task_id": TRAINER_ENV_REGISTRATION.task_id,
        "status": "unknown",
        "rsl_rl_importable": False,
        "rsl_rl_lib_version": None,
        "isaaclab_rl_importable": False,
        "isaaclab_rsl_rl_train_py_exists": False,
        "gymnasium_registration_available": False,
        "gym_spec_available": False,
        "env_cfg_entry_point": TRAINER_ENV_REGISTRATION.env_cfg_entry_point,
        "rsl_rl_cfg_entry_point": TRAINER_ENV_REGISTRATION.rsl_rl_cfg_entry_point,
        "env_cfg_imported": False,
        "agent_cfg_imported": False,
        "agent_cfg_available": False,
        "num_envs_hard_limit_ok": False,
        "max_iterations_hard_limit_ok": False,
        "device_cpu": False,
        "obs_groups_valid": False,
        "outputs_ignored_workspace_dirs": True,
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
        "errors": [],
    }
    try:
        import rsl_rl  # noqa: F401

        payload["rsl_rl_importable"] = True
    except Exception as exc:
        payload["errors"].append(f"rsl_rl_import_failed:{type(exc).__name__}:{exc}")
    try:
        payload["rsl_rl_lib_version"] = importlib.metadata.version("rsl-rl-lib")
    except Exception as exc:
        payload["errors"].append(f"rsl_rl_lib_version_failed:{type(exc).__name__}:{exc}")
    try:
        import isaaclab_rl  # noqa: F401

        payload["isaaclab_rl_importable"] = True
    except Exception as exc:
        payload["errors"].append(f"isaaclab_rl_import_failed:{type(exc).__name__}:{exc}")

    isaaclab_root = Path(os.environ.get("ISAACLAB_ROOT") or _workspace_root() / "external/IsaacLab")
    train_py = isaaclab_root / "scripts/reinforcement_learning/rsl_rl/train.py"
    payload["isaaclab_rsl_rl_train_py_exists"] = train_py.exists()

    try:
        import gymnasium as gym

        register_allgaits_go2_trainer_env()
        payload["gymnasium_registration_available"] = True
        spec = gym.spec(TRAINER_ENV_REGISTRATION.task_id)
        payload["gym_spec_available"] = spec is not None
        kwargs = dict(spec.kwargs or {})
        payload["gym_spec_kwargs"] = kwargs
        payload["env_cfg_entry_point"] = kwargs.get("env_cfg_entry_point")
        payload["rsl_rl_cfg_entry_point"] = kwargs.get("rsl_rl_cfg_entry_point")
    except Exception as exc:
        payload["errors"].append(f"gym_registration_failed:{type(exc).__name__}:{exc}")

    if payload.get("env_cfg_entry_point"):
        try:
            env_cfg_cls = _import_entry_point(str(payload["env_cfg_entry_point"]))
            payload["env_cfg_imported"] = True
            env_cfg = env_cfg_cls()
            payload["env_cfg_class"] = env_cfg_cls.__name__
            payload["env_cfg_num_envs"] = int(env_cfg.scene.num_envs)
            payload["env_cfg_device"] = str(env_cfg.sim.device)
            payload["num_envs_hard_limit_ok"] = int(env_cfg.scene.num_envs) == 1
            payload["device_cpu"] = str(env_cfg.sim.device) == "cpu"
        except Exception as exc:
            payload["errors"].append(f"env_cfg_import_failed:{type(exc).__name__}:{exc}")

    if payload.get("rsl_rl_cfg_entry_point"):
        try:
            agent_cfg_cls = _import_entry_point(str(payload["rsl_rl_cfg_entry_point"]))
            payload["agent_cfg_imported"] = True
            agent_cfg = agent_cfg_cls()
            payload["agent_cfg_available"] = True
            payload["agent_cfg_class"] = agent_cfg_cls.__name__
            payload["agent_cfg_max_iterations"] = int(agent_cfg.max_iterations)
            payload["agent_cfg_device"] = str(agent_cfg.device)
            payload["agent_cfg_obs_groups"] = dict(agent_cfg.obs_groups)
            payload["max_iterations_hard_limit_ok"] = int(agent_cfg.max_iterations) <= 1
            payload["obs_groups_valid"] = dict(agent_cfg.obs_groups) == {"policy": ["policy"], "critic": ["policy"]}
        except Exception as exc:
            payload["errors"].append(f"agent_cfg_import_failed:{type(exc).__name__}:{exc}")

    metadata = build_rsl_rl_config_payload()
    payload["metadata"] = metadata
    required = [
        "rsl_rl_importable",
        "isaaclab_rl_importable",
        "isaaclab_rsl_rl_train_py_exists",
        "gym_spec_available",
        "env_cfg_imported",
        "agent_cfg_available",
        "num_envs_hard_limit_ok",
        "max_iterations_hard_limit_ok",
        "device_cpu",
        "obs_groups_valid",
    ]
    payload["status"] = "passed" if all(bool(payload.get(key)) for key in required) else "failed"
    return payload


def _markdown(payload: dict[str, Any]) -> str:
    return "\n".join(
        [
            "# RSL-RL Config Discovery Smoke P6.4.1",
            "",
            f"- generated: `{payload['generated']}`",
            f"- status: `{payload['status']}`",
            f"- rsl_rl_importable: `{payload['rsl_rl_importable']}`",
            f"- rsl_rl_lib_version: `{payload['rsl_rl_lib_version']}`",
            f"- gym_spec_available: `{payload['gym_spec_available']}`",
            f"- env_cfg_imported: `{payload['env_cfg_imported']}`",
            f"- agent_cfg_available: `{payload['agent_cfg_available']}`",
            f"- max_iterations_hard_limit_ok: `{payload['max_iterations_hard_limit_ok']}`",
            "",
            "This smoke does not call train.py, instantiate OnPolicyRunner, run PPO, create checkpoints, or train.",
            "",
        ]
    )


def main() -> int:
    payload = build_payload()
    report_dir = _workspace_root() / "reports/p6_4_1"
    log_dir = _workspace_root() / "logs/p6_4_1"
    _write(report_dir / "rsl_rl_config_discovery_smoke.json", json.dumps(payload, indent=2) + "\n")
    _write(report_dir / "rsl_rl_config_discovery_smoke.md", _markdown(payload))
    _write(log_dir / "rsl_rl_config_discovery_smoke.log", json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
