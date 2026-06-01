#!/usr/bin/env python3
"""Child process for P6.4 AllGaits-Go2 RL env-style reset/step smoke."""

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
from allgaits.isaaclab_port.joint_order import GO2_CONTROL_JOINT_ORDER
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.rl_action_adapter import action_to_safe_joint_command
from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC
from allgaits.isaaclab_port.rl_observation import build_smoke_observation
from allgaits.isaaclab_port.rl_reward import compute_smoke_reward
from allgaits.isaaclab_port.rl_termination import check_smoke_termination
from allgaits.isaaclab_port.safety_limits import joint_limits_by_name, nominal_pose_control_order


MAX_RUNTIME_DELTA_RAD = 0.03


class ResultWriter:
    def __init__(self, output_json: Path) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "task_id": RL_ENV_SPEC.task_id,
            "gait": None,
            "action": None,
            "asset_spawn_attempted": False,
            "asset_spawn_success": False,
            "reset_attempted": False,
            "reset_success": False,
            "action_validated": False,
            "q_cmd_validated": False,
            "command_applied": False,
            "step_count_completed": 0,
            "observation_finite": False,
            "reward_finite": False,
            "termination_checked": False,
            "termination": None,
            "reward": None,
            "q_cmd_control_order": None,
            "q_actual_control_order": None,
            "dq_actual_control_order": None,
            "max_delta": None,
            "blend_alpha": None,
            "runtime_joint_names": None,
            "matched_joint_ids": None,
            "matched_joint_names": None,
            "joint_order_validated": False,
            "child_json_written_before_close": False,
            "close_called": False,
            "close_returned": False,
            "exception_type": None,
            "exception_message": None,
            "last_stage": "process_start",
            "stage_markers": [],
            "elapsed_sec": 0.0,
            "training_run": False,
            "official_training_stack_smoke": False,
            "micro_training": False,
            "real_robot_control": False,
            "torque_control": False,
            "video_recorded": False,
            "runtime_command_type": "joint_position_target",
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
        print(f"[p6_4_rl_env_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--gait", default="trot")
    parser.add_argument("--num-steps", type=int, default=20)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", type=Path, required=True)
    return parser


def _tensor_to_list(tensor: Any) -> list[float]:
    return [float(v) for v in tensor.detach().cpu().numpy().reshape(-1).tolist()]


def main() -> int:
    faulthandler.enable(all_threads=True)
    parser = build_parser()
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    writer = ResultWriter(args.output_json)
    writer.update(gait=args.gait, usd_path=str(args.usd_path), prim_path=args.prim_path, requested_num_steps=args.num_steps)

    simulation_app = None
    try:
        if args.num_steps < 1 or args.num_steps > RL_ENV_SPEC.max_episode_steps:
            raise ValueError("num_steps must be in [1, 20]")
        if not args.usd_path.exists():
            raise FileNotFoundError(f"Go2 USD not found: {args.usd_path}")
        action = nominal_action(mu=1.2, omega_hz=2.0)
        model = load_go2_kinematic_model()
        command = action_to_safe_joint_command(args.gait, action, model=model, max_runtime_delta_rad=MAX_RUNTIME_DELTA_RAD)
        if not command.command_path_success:
            raise RuntimeError(f"command path failed: {command.messages}")
        writer.update(
            action=[float(v) for v in action],
            action_validated=True,
            q_cmd_control_order=list(command.q_cmd_control_order),
            max_delta=command.runtime_max_delta_rad,
            blend_alpha=command.blend_alpha,
            q_cmd_validated=True,
        )

        writer.stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.stage("after_app_launcher")

        writer.stage("before_sim_context")
        import torch
        import isaaclab.sim as sim_utils
        from isaaclab.actuators import DCMotorCfg
        from isaaclab.assets import Articulation, ArticulationCfg
        from isaaclab.sim import SimulationCfg, SimulationContext

        sim = SimulationContext(SimulationCfg(dt=args.dt, device="cpu"))
        writer.stage("after_sim_context")

        writer.stage("before_articulation_spawn")
        writer.update(asset_spawn_attempted=True)
        robot_cfg = ArticulationCfg(
            prim_path=args.prim_path,
            spawn=sim_utils.UsdFileCfg(usd_path=str(args.usd_path)),
            init_state=ArticulationCfg.InitialStateCfg(
                pos=(0.0, 0.0, 0.4),
                joint_pos={".*_hip_joint": 0.0, ".*_thigh_joint": 0.8, ".*_calf_joint": -1.5},
                joint_vel={".*": 0.0},
            ),
            soft_joint_pos_limit_factor=0.9,
            actuators={
                "base_legs": DCMotorCfg(
                    joint_names_expr=[".*_hip_joint", ".*_thigh_joint", ".*_calf_joint"],
                    effort_limit=23.5,
                    saturation_effort=23.5,
                    velocity_limit=30.0,
                    stiffness=25.0,
                    damping=0.5,
                    friction=0.0,
                )
            },
        )
        robot = Articulation(robot_cfg)
        writer.update(asset_spawn_success=True)
        writer.stage("after_articulation_spawn")

        writer.stage("before_reset")
        writer.update(reset_attempted=True)
        sim.reset()
        robot.update(args.dt)
        writer.update(reset_success=True)
        writer.stage("after_reset")

        writer.stage("before_joint_order_validation")
        joint_ids, joint_names = robot.find_joints(list(GO2_CONTROL_JOINT_ORDER), preserve_order=True)
        joint_order_validated = list(joint_names) == list(GO2_CONTROL_JOINT_ORDER)
        writer.update(
            runtime_joint_names=list(robot.joint_names),
            matched_joint_ids=list(joint_ids),
            matched_joint_names=list(joint_names),
            joint_order_validated=joint_order_validated,
        )
        if not joint_order_validated:
            raise RuntimeError(f"Go2 joint order mismatch: {joint_names}")
        writer.stage("after_joint_order_validation")

        target_tensor = torch.tensor([command.q_cmd_control_order], dtype=torch.float32, device=sim.device)
        robot.set_joint_position_target(target_tensor, joint_ids=joint_ids)
        writer.update(command_applied=True)
        for step_index in range(args.num_steps):
            robot.write_data_to_sim()
            sim.step(render=False)
            robot.update(args.dt)
            writer.update(step_count_completed=step_index + 1)

        q_actual = _tensor_to_list(robot.data.joint_pos[0, joint_ids])
        dq_actual = _tensor_to_list(robot.data.joint_vel[0, joint_ids])
        obs = build_smoke_observation(q=q_actual, dq=dq_actual, last_action=action, gait_id=2.0)
        limits = joint_limits_by_name(model)
        lower = [limits[name].lower for name in GO2_CONTROL_JOINT_ORDER]
        upper = [limits[name].upper for name in GO2_CONTROL_JOINT_ORDER]
        reward = compute_smoke_reward(
            action=action,
            q_actual=q_actual,
            q_cmd=command.q_cmd_control_order,
            joint_lower=lower,
            joint_upper=upper,
            step_count=args.num_steps,
            previous_step_count=0,
            reset_success=True,
            command_applied=True,
        )
        termination = check_smoke_termination(
            step_count=args.num_steps,
            max_episode_steps=RL_ENV_SPEC.max_episode_steps,
            action=action,
            q_actual=q_actual,
            dq_actual=dq_actual,
            q_cmd=command.q_cmd_control_order,
            reward=reward.reward,
            joint_lower=lower,
            joint_upper=upper,
        )
        writer.update(
            q_actual_control_order=q_actual,
            dq_actual_control_order=dq_actual,
            observation_finite=bool(np.all(np.isfinite(obs))),
            reward_finite=bool(reward.reward_finite and reward.reward_valid),
            reward=reward.to_dict(),
            termination_checked=termination.termination_checked,
            termination=termination.to_dict(),
            child_json_written_before_close=True,
        )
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
