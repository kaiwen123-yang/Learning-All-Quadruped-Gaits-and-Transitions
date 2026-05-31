#!/usr/bin/env python3
"""Child process for P6.3 CPU-only AllGaits-Go2 commanded reset/step smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import sys
import time
from typing import Any, Iterable


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.joint_order import GO2_CONTROL_JOINT_ORDER, CONTROL_TO_NORMALIZED_URDF_INDICES, reorder_values
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.safety_limits import (
    CommandSafetyConfig,
    nominal_pose_control_order,
    validate_control_order_joint_targets,
)


MODES = ("neutral_hold", "tiny_perturbation", "commanded_single_gait", "commanded_all_gaits_snapshot")
MAX_RUNTIME_DELTA_RAD = 0.03


class ResultWriter:
    def __init__(self, output_json: Path) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "mode": None,
            "gait_name": None,
            "all_gaits_attempted": [],
            "action": None,
            "style_params": None,
            "q_neutral": list(nominal_pose_control_order()),
            "q_des_internal_order": None,
            "q_des_urdf_order": None,
            "q_cmd_control_order": None,
            "q_cmd_urdf_order": None,
            "max_delta": None,
            "blend_alpha": None,
            "joint_order_validated": False,
            "joint_limits_validated": False,
            "asset_spawn_attempted": False,
            "asset_spawn_success": False,
            "reset_attempted": False,
            "reset_success": False,
            "command_applied": False,
            "step_count_completed": 0,
            "child_json_written_before_close": False,
            "close_called": False,
            "close_returned": False,
            "exception_type": None,
            "exception_message": None,
            "stage_markers": [],
            "stage_results": [],
            "last_stage": "process_start",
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
        print(f"[p6_3_commanded_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


def _load_plan(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _plan_entry(plan: dict[str, Any], gait: str) -> dict[str, Any]:
    for item in plan.get("gaits", []):
        if item.get("gait_name") == gait:
            return item
    raise ValueError(f"target plan does not contain gait {gait}")


def _neutral_entry() -> dict[str, Any]:
    q = list(nominal_pose_control_order())
    return {
        "gait_name": None,
        "action": None,
        "style_params": None,
        "q_neutral_control_order": q,
        "q_des_internal_order": q,
        "q_des_control_order": q,
        "q_des_urdf_order": list(reorder_values(q, CONTROL_TO_NORMALIZED_URDF_INDICES)),
        "q_cmd_control_order": q,
        "q_cmd_urdf_order": list(reorder_values(q, CONTROL_TO_NORMALIZED_URDF_INDICES)),
        "runtime_max_delta_rad": 0.0,
        "blend_alpha": 0.0,
    }


def _tiny_entry() -> dict[str, Any]:
    q = list(nominal_pose_control_order())
    q_cmd = list(q)
    q_cmd[0] += 0.005
    q_cmd[3] -= 0.005
    q_cmd[6] += 0.005
    q_cmd[9] -= 0.005
    return {
        "gait_name": None,
        "action": None,
        "style_params": None,
        "q_neutral_control_order": q,
        "q_des_internal_order": q_cmd,
        "q_des_control_order": q_cmd,
        "q_des_urdf_order": list(reorder_values(q_cmd, CONTROL_TO_NORMALIZED_URDF_INDICES)),
        "q_cmd_control_order": q_cmd,
        "q_cmd_urdf_order": list(reorder_values(q_cmd, CONTROL_TO_NORMALIZED_URDF_INDICES)),
        "runtime_max_delta_rad": 0.005,
        "blend_alpha": 1.0,
    }


def _entries_for_mode(mode: str, plan: dict[str, Any] | None) -> list[tuple[str, dict[str, Any], int]]:
    if mode == "neutral_hold":
        return [("neutral_hold", _neutral_entry(), 5)]
    if mode == "tiny_perturbation":
        return [("tiny_perturbation", _tiny_entry(), 5)]
    if mode == "commanded_single_gait":
        if plan is None:
            raise ValueError("commanded_single_gait requires --target-plan")
        gait = plan.get("selected_single_gait")
        if not gait:
            raise ValueError("target plan has no selected_single_gait")
        return [("commanded_single_gait", _plan_entry(plan, str(gait)), 20)]
    if mode == "commanded_all_gaits_snapshot":
        if plan is None:
            raise ValueError("commanded_all_gaits_snapshot requires --target-plan")
        entries: list[tuple[str, dict[str, Any], int]] = []
        for item in plan.get("gaits", []):
            if item.get("status") != "passed":
                raise ValueError(f"target plan contains non-passing gait: {item.get('gait_name')}")
            entries.append(("commanded_all_gaits_snapshot", item, 1))
        if len(entries) != 9:
            raise ValueError("all-gaits snapshot requires exactly 9 passing gaits")
        return entries
    raise ValueError(f"unknown mode: {mode}")


def _safe_runtime_entry(entry: dict[str, Any], model: Any) -> tuple[list[float], dict[str, Any]]:
    q_cmd = [float(v) for v in entry["q_cmd_control_order"]]
    safety = validate_control_order_joint_targets(
        q_cmd,
        model,
        reference=nominal_pose_control_order(),
        config=CommandSafetyConfig(max_target_delta_rad=MAX_RUNTIME_DELTA_RAD),
    )
    return q_cmd, safety.to_dict()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--usd-path", type=Path, required=True)
    parser.add_argument("--prim-path", default="/World/Go2")
    parser.add_argument("--mode", choices=MODES, required=True)
    parser.add_argument("--target-plan", type=Path)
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
    writer = ResultWriter(args.output_json)
    writer.update(
        mode=args.mode,
        usd_path=str(args.usd_path),
        prim_path=args.prim_path,
        requested_num_steps=args.num_steps,
        dt=args.dt,
        target_plan=str(args.target_plan) if args.target_plan else None,
    )

    simulation_app = None
    try:
        plan = _load_plan(args.target_plan)
        stage_entries = _entries_for_mode(args.mode, plan)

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

        model = load_go2_kinematic_model()
        total_steps = 0
        attempted_gaits: list[str] = []
        applied_any = False
        all_limits_valid = True
        for stage_name, entry, stage_cap in stage_entries:
            gait_name = entry.get("gait_name")
            if gait_name:
                attempted_gaits.append(str(gait_name))
            steps = max(1, min(int(args.num_steps), stage_cap))
            writer.stage(f"before_{stage_name}_{gait_name or 'no_gait'}")
            q_cmd, safety = _safe_runtime_entry(entry, model)
            all_limits_valid = all_limits_valid and bool(safety.get("success"))
            max_delta = float(safety.get("max_abs_delta_rad") or 0.0)
            stage_result: dict[str, Any] = {
                "stage": stage_name,
                "success": False,
                "gait_name": gait_name,
                "action": entry.get("action"),
                "style_params": entry.get("style_params"),
                "q_neutral": list(nominal_pose_control_order()),
                "q_des_internal_order": entry.get("q_des_internal_order"),
                "q_des_control_order": entry.get("q_des_control_order"),
                "q_des_urdf_order": entry.get("q_des_urdf_order"),
                "q_cmd_control_order": q_cmd,
                "q_cmd_urdf_order": entry.get("q_cmd_urdf_order"),
                "max_delta": max_delta,
                "blend_alpha": entry.get("blend_alpha"),
                "joint_limits_validated": bool(safety.get("success")),
                "safety": safety,
                "joint_order_validated": joint_order_validated,
                "step_count_completed": 0,
                "command_applied": False,
            }
            if not safety.get("success"):
                writer.payload["stage_results"].append(stage_result)
                writer.update(joint_limits_validated=False)
                raise RuntimeError(f"{stage_name} safety failed: {safety.get('violations')}")
            target_tensor = torch.tensor([q_cmd], dtype=torch.float32, device=sim.device)
            robot.set_joint_position_target(target_tensor, joint_ids=joint_ids)
            stage_result["command_applied"] = True
            applied_any = True
            for _ in range(steps):
                robot.write_data_to_sim()
                sim.step(render=False)
                robot.update(args.dt)
                total_steps += 1
                stage_result["step_count_completed"] += 1
                writer.update(step_count_completed=total_steps)
            stage_result["success"] = True
            writer.payload["stage_results"].append(stage_result)
            writer.update(
                gait_name=gait_name,
                all_gaits_attempted=attempted_gaits,
                action=entry.get("action"),
                style_params=entry.get("style_params"),
                q_des_internal_order=entry.get("q_des_internal_order"),
                q_des_urdf_order=entry.get("q_des_urdf_order"),
                q_cmd_control_order=q_cmd,
                q_cmd_urdf_order=entry.get("q_cmd_urdf_order"),
                max_delta=max_delta,
                blend_alpha=entry.get("blend_alpha"),
                joint_limits_validated=all_limits_valid,
                command_applied=applied_any,
            )
            writer.stage(f"after_{stage_name}_{gait_name or 'no_gait'}")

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
