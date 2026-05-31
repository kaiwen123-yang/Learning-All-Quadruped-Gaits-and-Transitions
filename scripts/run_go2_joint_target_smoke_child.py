#!/usr/bin/env python3
"""Child process for CPU-only Go2 joint position target smoke."""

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


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.joint_order import GO2_CONTROL_JOINT_ORDER
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.safety_limits import nominal_pose_control_order, validate_control_order_joint_targets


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
            "joint_order_validated": False,
            "safe_joint_target_applied": False,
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
            "real_robot_control": False,
            "command_mode": "neutral_position_target_hold",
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
        print(f"[go2_joint_target_smoke_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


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
        writer.update(reset_success=True)
        robot.update(args.dt)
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

        writer.stage("before_safety_validation")
        model = load_go2_kinematic_model()
        q_target = nominal_pose_control_order()
        safety = validate_control_order_joint_targets(q_target, model, reference=q_target)
        writer.update(q_target_control_order=list(q_target), command_safety=safety.to_dict())
        if not safety.success:
            raise RuntimeError(f"joint target safety failed: {safety.violations}")
        writer.stage("after_safety_validation")

        writer.stage("before_joint_target_step")
        target_tensor = torch.tensor([q_target], dtype=torch.float32, device=sim.device)
        robot.set_joint_position_target(target_tensor, joint_ids=joint_ids)
        completed = 0
        writer.update(safe_joint_target_applied=True, step_attempted=args.num_steps > 0)
        for _ in range(args.num_steps):
            robot.write_data_to_sim()
            sim.step(render=False)
            robot.update(args.dt)
            completed += 1
            writer.update(step_count_completed=completed)
        writer.stage("after_joint_target_step")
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
