#!/usr/bin/env python3
"""Inspect local Isaac Lab env/task API without launching Isaac Sim."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]


def _workspace_root() -> Path:
    return Path(
        os.environ.get("ALLGAITS_WORKSPACE_ROOT")
        or os.environ.get("CANONICAL_WORKSPACE_ROOT")
        or REPO_ROOT
    )


def _isaaclab_root() -> Path:
    return Path(os.environ.get("ISAACLAB_ROOT") or _workspace_root() / "external/IsaacLab")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _find_methods(source: str) -> list[str]:
    return sorted(set(re.findall(r"def (_[a-zA-Z0-9_]+)\(", source)))


def build_payload() -> dict[str, Any]:
    root = _isaaclab_root()
    files = {
        "direct_rl_env": root / "source/isaaclab/isaaclab/envs/direct_rl_env.py",
        "direct_rl_env_cfg": root / "source/isaaclab/isaaclab/envs/direct_rl_env_cfg.py",
        "manager_based_rl_env": root / "source/isaaclab/isaaclab/envs/manager_based_rl_env.py",
        "manager_based_rl_env_cfg": root / "source/isaaclab/isaaclab/envs/manager_based_rl_env_cfg.py",
        "configclass": root / "source/isaaclab/isaaclab/utils/configclass.py",
        "cartpole_env": root / "source/isaaclab_tasks/isaaclab_tasks/direct/cartpole/cartpole_env.py",
        "cartpole_registration": root / "source/isaaclab_tasks/isaaclab_tasks/direct/cartpole/__init__.py",
        "rsl_rl_train": root / "scripts/reinforcement_learning/rsl_rl/train.py",
        "rsl_rl_cfg": root / "source/isaaclab_rl/isaaclab_rl/rsl_rl/rl_cfg.py",
        "parse_cfg": root / "source/isaaclab_tasks/isaaclab_tasks/utils/parse_cfg.py",
    }
    evidence: dict[str, str] = {}
    missing: list[str] = []
    for key, path in files.items():
        if path.exists():
            evidence[key] = str(path)
        else:
            missing.append(key)

    direct_src = _read(files["direct_rl_env"]) if files["direct_rl_env"].exists() else ""
    cartpole_src = _read(files["cartpole_env"]) if files["cartpole_env"].exists() else ""
    cartpole_reg_src = _read(files["cartpole_registration"]) if files["cartpole_registration"].exists() else ""
    train_src = _read(files["rsl_rl_train"]) if files["rsl_rl_train"].exists() else ""
    parse_cfg_src = _read(files["parse_cfg"]) if files["parse_cfg"].exists() else ""
    cfg_src = _read(files["direct_rl_env_cfg"]) if files["direct_rl_env_cfg"].exists() else ""

    required_methods = [
        "_setup_scene",
        "_pre_physics_step",
        "_apply_action",
        "_get_observations",
        "_get_rewards",
        "_get_dones",
        "_reset_idx",
    ]
    direct_methods = _find_methods(direct_src)
    cartpole_methods = _find_methods(cartpole_src)
    registration_pattern = {
        "gym_register": "gym.register(" in cartpole_reg_src,
        "env_cfg_entry_point": "env_cfg_entry_point" in cartpole_reg_src,
        "rsl_rl_cfg_entry_point": "rsl_rl_cfg_entry_point" in cartpole_reg_src,
        "string_entry_points": "entry_point=f" in cartpole_reg_src or "entry_point=" in cartpole_reg_src,
    }
    rsl_rl_config_pattern = {
        "train_uses_hydra_task_config": "hydra_task_config" in train_src,
        "train_uses_gym_make": "gym.make" in train_src,
        "train_calls_runner_learn": "runner.learn" in train_src,
        "registry_env_cfg": "env_cfg_entry_point" in train_src or "env_cfg_entry_point" in parse_cfg_src,
        "registry_rsl_rl_cfg": "rsl_rl_cfg_entry_point" in train_src or "rsl_rl_cfg_entry_point" in parse_cfg_src,
    }
    required_cfg_fields = [
        "decimation",
        "episode_length_s",
        "sim: SimulationCfg",
        "scene: InteractiveSceneCfg",
        "action_space",
        "observation_space",
        "state_space",
    ]
    direct_cfg_support = {field: field in cfg_src or field.split(":")[0] in cfg_src for field in required_cfg_fields}
    api_clear = (
        not missing
        and "class DirectRLEnv" in direct_src
        and "class DirectRLEnvCfg" in cfg_src
        and "class ManagerBasedRLEnv" in _read(files["manager_based_rl_env"])
        and all(method in cartpole_methods for method in required_methods)
        and all(registration_pattern.values())
        and rsl_rl_config_pattern["registry_env_cfg"]
        and rsl_rl_config_pattern["registry_rsl_rl_cfg"]
    )
    blocker = None if api_clear else "blocked_api_unclear_or_missing_local_evidence"
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "isaaclab_root": str(root),
        "direct_rl_env_available": "class DirectRLEnv" in direct_src,
        "direct_rl_env_cfg_available": "class DirectRLEnvCfg" in cfg_src,
        "manager_based_env_available": files["manager_based_rl_env"].exists(),
        "manager_based_env_cfg_available": files["manager_based_rl_env_cfg"].exists(),
        "configclass_available": files["configclass"].exists(),
        "recommended_env_type": "DirectRLEnv" if api_clear else "unclear",
        "required_methods": required_methods,
        "direct_rl_env_base_methods": direct_methods,
        "cartpole_template_methods": cartpole_methods,
        "required_cfg_fields": direct_cfg_support,
        "registration_pattern": registration_pattern,
        "rsl_rl_config_pattern": rsl_rl_config_pattern,
        "uncertainty": [] if api_clear else missing,
        "blocker_if_any": blocker,
        "evidence_files": evidence,
        "trainer_compatible_env_status": "api_clear_direct_rl_env" if api_clear else "blocked_api_unclear",
        "launches_isaac_runtime": False,
        "training_run": False,
    }


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Isaac Lab Env Task API Inspection P6.4.1",
        "",
        f"- generated: `{payload['generated']}`",
        f"- direct_rl_env_available: `{payload['direct_rl_env_available']}`",
        f"- manager_based_env_available: `{payload['manager_based_env_available']}`",
        f"- recommended_env_type: `{payload['recommended_env_type']}`",
        f"- blocker_if_any: `{payload['blocker_if_any']}`",
        "",
        "## Required Methods",
        "",
    ]
    lines.extend(f"- `{method}`" for method in payload["required_methods"])
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "This inspection reads local source only. It does not launch Isaac, instantiate an env, run training, or create checkpoints.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    payload = build_payload()
    report_dir = _workspace_root() / "reports/p6_4_1"
    log_dir = _workspace_root() / "logs/p6_4_1"
    _write(report_dir / "isaaclab_env_task_api_inspection.json", json.dumps(payload, indent=2) + "\n")
    _write(report_dir / "isaaclab_env_task_api_inspection.md", _markdown(payload))
    _write(log_dir / "isaaclab_env_task_api_inspection.log", json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["blocker_if_any"] is None else 1


if __name__ == "__main__":
    raise SystemExit(main())
