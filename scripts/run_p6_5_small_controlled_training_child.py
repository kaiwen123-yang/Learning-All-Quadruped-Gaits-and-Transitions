#!/usr/bin/env python3
"""Child process for P6.5 1-env/1-iteration RSL-RL training loop smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import shutil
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
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--log-dir", type=Path, required=True)
    parser.add_argument("--checkpoint-dir", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--num-envs", type=int, default=1)
    parser.add_argument("--max-iterations", type=int, default=1)
    parser.add_argument("--gait", default="trot")
    parser.add_argument("--dt", type=float, default=0.01)
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    return parser


def _find_checkpoints(path: Path) -> list[Path]:
    if not path.exists():
        return []
    return sorted(
        [
            item
            for item in path.rglob("*")
            if item.is_file() and item.suffix.lower() in {".pt", ".pth", ".ckpt"}
        ]
    )


def _move_forced_checkpoints(log_dir: Path, checkpoint_dir: Path) -> list[dict[str, str]]:
    moved: list[dict[str, str]] = []
    checkpoint_dir.mkdir(parents=True, exist_ok=True)
    for path in _find_checkpoints(log_dir):
        target = checkpoint_dir / path.name
        if target.exists():
            target = checkpoint_dir / f"{int(time.time())}_{path.name}"
        shutil.move(str(path), str(target))
        moved.append({"from": str(path), "to": str(target)})
    return moved


def main() -> int:
    started = time.monotonic()
    parser = _parser()
    args = parser.parse_args()
    from isaaclab.app import AppLauncher

    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "task_id": args.task,
        "training_type": "small_controlled_smoke",
        "stage": "start",
        "num_envs": args.num_envs,
        "max_iterations": args.max_iterations,
        "device": "cpu",
        "headless": True,
        "log_dir": str(args.log_dir),
        "checkpoint_dir": str(args.checkpoint_dir),
        "app_created": False,
        "env_created": False,
        "runner_created": False,
        "training_loop_started": False,
        "training_loop_exited": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
        "checkpoint_files": [],
        "moved_checkpoints": [],
        "video_recorded": False,
        "online_wandb": False,
        "real_robot_control": False,
        "allgaits_reproduction_claim": False,
        "paper_result_claim": False,
        "performance_claim": False,
        "convergence_claim": False,
        "gait_learning_claim": False,
        "COT_claim": False,
        "strict_reproduction": False,
        "safe_to_deploy_real_robot": False,
        "child_json_written_before_close": False,
        "close_called": False,
        "close_returned": False,
        "status": "unknown",
        "elapsed_sec": 0.0,
    }
    _write_json(args.output_json, payload)
    env = None
    simulation_app = None
    try:
        if args.num_envs != 1:
            raise ValueError("P6.5 smoke is limited to num_envs=1")
        if args.max_iterations != 1:
            raise ValueError("P6.5 smoke is limited to max_iterations=1")
        if not args.usd_path.exists():
            raise FileNotFoundError(f"Go2 USD not found: {args.usd_path}")
        os.environ["GO2_USD_PATH"] = str(args.usd_path)
        os.environ["ALLGAITS_GO2_USD_PATH"] = str(args.usd_path)
        args.log_dir.mkdir(parents=True, exist_ok=True)
        args.checkpoint_dir.mkdir(parents=True, exist_ok=True)

        payload["stage"] = "before_applauncher"
        _write_json(args.output_json, payload)
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        payload["app_created"] = True
        payload["stage"] = "after_applauncher"
        _write_json(args.output_json, payload)

        import gymnasium as gym
        from rsl_rl.runners import OnPolicyRunner
        from isaaclab_rl.rsl_rl import RslRlVecEnvWrapper
        from isaaclab_tasks.utils.parse_cfg import load_cfg_from_registry

        register_allgaits_go2_trainer_env()
        env_cfg = load_cfg_from_registry(args.task, "env_cfg_entry_point")
        agent_cfg = load_cfg_from_registry(args.task, "rsl_rl_cfg_entry_point")
        env_cfg.scene.num_envs = 1
        env_cfg.sim.device = "cpu"
        env_cfg.sim.dt = args.dt
        env_cfg.sim.render_interval = env_cfg.decimation
        env_cfg.default_gait = args.gait
        env_cfg.log_dir = str(args.log_dir)
        agent_cfg.max_iterations = 1
        agent_cfg.device = "cpu"
        agent_cfg.resume = False
        agent_cfg.logger = "tensorboard"
        agent_cfg.save_interval = 1000000

        payload.update(
            {
                "stage": "before_gym_make",
                "env_cfg_num_envs": int(env_cfg.scene.num_envs),
                "env_cfg_device": str(env_cfg.sim.device),
                "agent_cfg_max_iterations": int(agent_cfg.max_iterations),
                "agent_cfg_device": str(agent_cfg.device),
                "agent_cfg_logger": str(agent_cfg.logger),
                "agent_cfg_save_interval": int(agent_cfg.save_interval),
            }
        )
        _write_json(args.output_json, payload)
        env = gym.make(args.task, cfg=env_cfg, render_mode=None)
        payload["env_created"] = True
        payload["stage"] = "after_gym_make_before_wrap"
        _write_json(args.output_json, payload)
        env = RslRlVecEnvWrapper(env, clip_actions=agent_cfg.clip_actions)
        runner = OnPolicyRunner(env, agent_cfg.to_dict(), log_dir=str(args.log_dir), device=agent_cfg.device)
        payload["runner_created"] = True
        payload["stage"] = "before_runner_learn"
        _write_json(args.output_json, payload)
        payload["training_loop_started"] = True
        _write_json(args.output_json, payload)
        runner.learn(num_learning_iterations=1, init_at_random_ep_len=True)
        payload["training_loop_exited"] = True
        payload["optimizer_run"] = True
        payload["ppo_update_run"] = True
        moved = _move_forced_checkpoints(args.log_dir, args.checkpoint_dir)
        payload["moved_checkpoints"] = moved
        payload["checkpoint_files"] = [item["to"] for item in moved]
        payload["checkpoint_created"] = bool(moved or _find_checkpoints(args.log_dir))
        payload["stage"] = "after_runner_learn_before_close"
        payload["status"] = "passed"
        payload["child_json_written_before_close"] = True
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        payload["close_called"] = True
        payload["stage"] = "before_close"
        _write_json(args.output_json, payload)
        env.close()
        env = None
        if simulation_app is not None:
            simulation_app.close()
        payload["close_returned"] = True
        payload["stage"] = "after_close"
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        return 0
    except Exception as exc:
        payload["stage"] = "exception"
        payload["status"] = "failed"
        payload["exception_type"] = type(exc).__name__
        payload["exception_message"] = str(exc)
        payload["elapsed_sec"] = round(time.monotonic() - started, 3)
        _write_json(args.output_json, payload)
        raise


if __name__ == "__main__":
    raise SystemExit(main())
