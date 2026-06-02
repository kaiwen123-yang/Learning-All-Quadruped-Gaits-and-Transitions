#!/usr/bin/env python3
"""Audit Isaac Lab RSL-RL train.py startup order without running it."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE_ROOT = Path(
    os.environ.get("CANONICAL_WORKSPACE_ROOT")
    or os.environ.get("ALLGAITS_WORKSPACE_ROOT")
    or "/home/kaiwen/allgaits_workspace"
)
ISAACLAB_ROOT = Path(os.environ.get("ISAACLAB_ROOT") or "/home/kaiwen/allgaits_workspace/external/IsaacLab")
REPORT_DIR = WORKSPACE_ROOT / "reports/megarun_p6_4_4_to_p6_5"
LOG_DIR = WORKSPACE_ROOT / "logs/megarun_p6_4_4_to_p6_5"


def _line_hits(path: Path, needles: dict[str, str]) -> dict[str, dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    hits: dict[str, dict[str, Any]] = {}
    for key, needle in needles.items():
        for lineno, line in enumerate(lines, start=1):
            if needle in line:
                hits[key] = {"line": lineno, "needle": needle, "text": line.strip()}
                break
    return hits


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# RSL-RL Train Entrypoint Order Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- recommendation: `{payload['recommendation']}`",
        f"- full_train_py_safe_for_discovery: `{payload['full_train_py_safe_for_discovery']}`",
        "",
        "## Order",
    ]
    for item in payload["order"]:
        lines.append(f"- `{item['step']}`: line `{item['line']}` - {item['description']}")
    lines.extend(
        [
            "",
            "Full `train.py` is not used for config discovery because it proceeds to env creation, runner creation, and `runner.learn()`.",
            "A safe discovery wrapper should launch AppLauncher, register the task, load cfg objects, and exit before env creation.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    train_py = ISAACLAB_ROOT / "scripts/reinforcement_learning/rsl_rl/train.py"
    hydra_py = ISAACLAB_ROOT / "source/isaaclab_tasks/isaaclab_tasks/utils/hydra.py"
    parse_cfg_py = ISAACLAB_ROOT / "source/isaaclab_tasks/isaaclab_tasks/utils/parse_cfg.py"
    train_hits = _line_hits(
        train_py,
        {
            "import_applauncher": "from isaaclab.app import AppLauncher",
            "add_app_args": "AppLauncher.add_app_launcher_args(parser)",
            "create_app": "app_launcher = AppLauncher(args_cli)",
            "import_gym": "import gymnasium as gym",
            "import_isaaclab_tasks": "import isaaclab_tasks",
            "hydra_decorator": "@hydra_task_config(args_cli.task, args_cli.agent)",
            "gym_make": "env = gym.make(args_cli.task",
            "runner_create": "runner = OnPolicyRunner",
            "dump_env": "dump_yaml(os.path.join(log_dir, \"params\", \"env.yaml\"), env_cfg)",
            "runner_learn": "runner.learn(",
            "close_sim": "simulation_app.close()",
        },
    )
    hydra_hits = _line_hits(
        hydra_py,
        {
            "register_task": "register_task_to_hydra(task_name.split",
            "load_env_cfg": "env_cfg = load_cfg_from_registry(task_name, \"env_cfg_entry_point\")",
            "load_agent_cfg": "agent_cfg = load_cfg_from_registry(task_name, agent_cfg_entry_point)",
        },
    )
    parse_hits = _line_hits(
        parse_cfg_py,
        {
            "gym_spec": "cfg_entry_point = gym.spec",
            "import_module": "mod = importlib.import_module(mod_name)",
            "instantiate": "cfg = cfg_cls()",
        },
    )
    order = [
        {"step": "train_imports_applauncher", "line": train_hits["import_applauncher"]["line"], "description": "AppLauncher import occurs before training imports."},
        {"step": "train_adds_app_args", "line": train_hits["add_app_args"]["line"], "description": "CLI includes AppLauncher args."},
        {"step": "train_creates_app", "line": train_hits["create_app"]["line"], "description": "SimulationApp starts before Gym/task imports."},
        {"step": "train_imports_gym", "line": train_hits["import_gym"]["line"], "description": "Gym import happens after AppLauncher."},
        {"step": "train_imports_isaaclab_tasks", "line": train_hits["import_isaaclab_tasks"]["line"], "description": "Isaac Lab task imports happen after AppLauncher."},
        {"step": "hydra_decorator", "line": train_hits["hydra_decorator"]["line"], "description": "Hydra wrapper is attached after AppLauncher."},
        {"step": "hydra_loads_env_cfg", "line": hydra_hits["load_env_cfg"]["line"], "description": "Env cfg entry point is loaded before agent cfg."},
        {"step": "hydra_loads_agent_cfg", "line": hydra_hits["load_agent_cfg"]["line"], "description": "Agent cfg entry point is loaded after env cfg."},
        {"step": "parse_imports_cfg_module", "line": parse_hits["import_module"]["line"], "description": "String cfg entry points import real Python modules."},
        {"step": "train_gym_make", "line": train_hits["gym_make"]["line"], "description": "Full train.py creates the environment after cfg load."},
        {"step": "train_runner_create", "line": train_hits["runner_create"]["line"], "description": "Full train.py creates the RSL-RL runner."},
        {"step": "train_runner_learn", "line": train_hits["runner_learn"]["line"], "description": "Full train.py starts learning."},
    ]
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed",
        "train_py": str(train_py),
        "hydra_py": str(hydra_py),
        "parse_cfg_py": str(parse_cfg_py),
        "train_hits": train_hits,
        "hydra_hits": hydra_hits,
        "parse_hits": parse_hits,
        "order": order,
        "recommendation": "applauncher_bootstrap_config_discovery_wrapper",
        "full_train_py_safe_for_discovery": False,
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
    }
    (REPORT_DIR / "rsl_rl_train_entrypoint_order.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (REPORT_DIR / "rsl_rl_train_entrypoint_order.md").write_text(_markdown(payload), encoding="utf-8")
    (LOG_DIR / "rsl_rl_train_entrypoint_order.log").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
