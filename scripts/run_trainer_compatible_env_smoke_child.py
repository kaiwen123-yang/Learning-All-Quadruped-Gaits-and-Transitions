#!/usr/bin/env python3
"""Child process for P6.4.1 trainer-compatible env reset/step smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.action_interface import nominal_action
from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC
from allgaits.isaaclab_port.trainer_env.registration import register_allgaits_go2_trainer_env
from allgaits.isaaclab_port.trainer_env.runtime_wrapper import validate_trainer_runtime_policy


class ResultWriter:
    def __init__(self, output_json: Path) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "task_id": RL_ENV_SPEC.task_id,
            "env_instantiated": False,
            "task_name_validated": False,
            "reset_success": False,
            "action_validated": False,
            "command_path_success": False,
            "command_applied": False,
            "step_count_completed": 0,
            "observation_finite": False,
            "reward_finite": False,
            "termination_checked": False,
            "terminated": None,
            "truncated": None,
            "extras_keys": [],
            "no_optimizer": True,
            "no_training_update": True,
            "checkpoint_created": False,
            "video_recorded": False,
            "real_robot_control": False,
            "close_called": False,
            "close_returned": False,
            "child_json_written_before_close": False,
            "exception_type": None,
            "exception_message": None,
            "last_stage": "process_start",
            "stage_markers": [],
            "elapsed_sec": 0.0,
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
        print(f"[trainer_env_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--task", default=RL_ENV_SPEC.task_id)
    parser.add_argument("--gait", default="trot")
    parser.add_argument("--num-steps", type=int, default=20)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _obs_finite(obs: Any) -> bool:
    if isinstance(obs, dict):
        obs = obs.get("policy")
    if hasattr(obs, "detach"):
        arr = obs.detach().cpu().numpy()
    else:
        arr = np.asarray(obs, dtype=float)
    return bool(arr.shape[-1] == RL_ENV_SPEC.observation_dim and np.all(np.isfinite(arr)))


def _reward_finite(reward: Any) -> bool:
    if hasattr(reward, "detach"):
        arr = reward.detach().cpu().numpy()
    else:
        arr = np.asarray(reward, dtype=float)
    return bool(np.all(np.isfinite(arr)))


def main() -> int:
    faulthandler.enable(all_threads=True)
    parser = build_parser()
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    writer = ResultWriter(args.output_json)
    writer.update(task=args.task, gait=args.gait, usd_path=str(args.usd_path), prim_path=args.prim_path)
    env = None
    simulation_app = None
    try:
        validate_trainer_runtime_policy(
            cpu_only=True,
            parent_child=True,
            timeout_sec=1200,
            num_envs=1,
            env_steps=args.num_steps,
            optimizer=False,
            ppo_update=False,
            checkpoint=False,
        )
        if args.task != RL_ENV_SPEC.task_id:
            raise ValueError(f"unexpected task id: {args.task}")
        if not args.usd_path.exists():
            raise FileNotFoundError(f"Go2 USD not found: {args.usd_path}")
        os.environ["GO2_USD_PATH"] = str(args.usd_path)
        os.environ["ALLGAITS_GO2_USD_PATH"] = str(args.usd_path)

        writer.stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.stage("after_app_launcher")

        writer.stage("before_env_import")
        import torch
        import gymnasium as gym

        from allgaits.isaaclab_port.trainer_env.allgaits_go2_direct_env_cfg import AllGaitsGo2DirectEnvCfg

        register_allgaits_go2_trainer_env()
        cfg = AllGaitsGo2DirectEnvCfg()
        cfg.scene.num_envs = 1
        cfg.sim.device = "cpu"
        cfg.sim.dt = args.dt
        cfg.sim.render_interval = cfg.decimation
        cfg.episode_length_s = args.num_steps * args.dt
        cfg.default_gait = args.gait
        cfg.max_runtime_delta_rad = 0.03
        writer.stage("after_env_import")

        writer.stage("before_gym_make")
        env = gym.make(args.task, cfg=cfg, render_mode=None)
        writer.update(env_instantiated=True, task_name_validated=True)
        writer.stage("after_gym_make")

        writer.stage("before_reset")
        obs, extras = env.reset()
        writer.update(reset_success=True, observation_finite=_obs_finite(obs), extras_keys=sorted((extras or {}).keys()))
        writer.stage("after_reset")

        action = torch.tensor([nominal_action(mu=1.2, omega_hz=2.0)], dtype=torch.float32, device=env.unwrapped.device)
        writer.update(action_validated=True)
        for step_index in range(args.num_steps):
            obs, reward, terminated, truncated, extras = env.step(action)
            allgaits_command = (extras or {}).get("allgaits_command", {})
            writer.update(
                step_count_completed=step_index + 1,
                observation_finite=_obs_finite(obs),
                reward_finite=_reward_finite(reward),
                termination_checked="allgaits_termination" in (extras or {}),
                command_path_success=bool(allgaits_command.get("command_path_success")),
                command_applied=True,
                terminated=bool(terminated.detach().cpu().numpy()[0]),
                truncated=bool(truncated.detach().cpu().numpy()[0]),
                extras_keys=sorted((extras or {}).keys()),
            )
        writer.update(child_json_written_before_close=True)
        writer.stage("before_close")
        if env is not None:
            writer.update(close_called=True)
            env.close()
            writer.update(close_returned=True)
        elif simulation_app is not None:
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
