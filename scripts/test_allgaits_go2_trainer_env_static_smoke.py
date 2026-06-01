#!/usr/bin/env python3
"""Static P6.4.1 trainer-compatible env smoke without Isaac runtime."""

from __future__ import annotations

import ast
from datetime import datetime
import json
import os
from pathlib import Path
import sys
from typing import Any

import numpy as np


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.isaaclab_port.action_interface import DEFAULT_ACTION_SPEC, nominal_action
from allgaits.isaaclab_port.joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, GO2_CONTROL_JOINT_ORDER
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.rl_action_adapter import action_to_safe_joint_command
from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC
from allgaits.isaaclab_port.rl_observation import build_smoke_observation
from allgaits.isaaclab_port.rl_reward import REWARD_BOUNDARY, compute_smoke_reward
from allgaits.isaaclab_port.rl_termination import check_smoke_termination
from allgaits.isaaclab_port.safety_limits import joint_limits_by_name, nominal_pose_control_order
from allgaits.isaaclab_port.trainer_env.registration import build_trainer_registration_payload
from allgaits.isaaclab_port.trainer_env.rsl_rl_config import build_rsl_rl_config_payload
from allgaits.isaaclab_port.trainer_env.runtime_wrapper import (
    TRAINER_RUNTIME_POLICY,
    validate_trainer_runtime_policy,
)


def _workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT") or os.environ.get("CANONICAL_WORKSPACE_ROOT") or REPO_ROOT)


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _write_markdown(path: Path, payload: dict[str, Any]) -> None:
    lines = [
        "# Trainer Env Static Smoke P6.4.1",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- task_id: `{payload['task_id']}`",
        f"- recommended_env_type: `{payload['registration']['recommended_env_type']}`",
        f"- action_dim: `{payload['action_spec']['action_dim']}`",
        f"- observation_dim: `{payload['observation_spec']['observation_dim']}`",
        f"- reward_finite: `{payload['reward']['reward_finite']}`",
        f"- termination_checked: `{payload['termination']['termination_checked']}`",
        f"- normal_import_launches_isaac: `{payload['normal_import_launches_isaac']}`",
        "",
        "No Isaac runtime, trainer loop, PPO update, checkpoint, video, performance claim, COT claim, paper result claim, or real robot control is used by this static smoke.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def _direct_source_checks() -> dict[str, bool]:
    env_dir = SRC / "allgaits/isaaclab_port/trainer_env"
    env_source = (env_dir / "allgaits_go2_direct_env.py").read_text(encoding="utf-8")
    cfg_source = (env_dir / "allgaits_go2_direct_env_cfg.py").read_text(encoding="utf-8")
    env_tree = ast.parse(env_source)
    classes = {node.name: node for node in env_tree.body if isinstance(node, ast.ClassDef)}
    methods = {node.name for node in classes["AllGaitsGo2DirectEnv"].body if isinstance(node, ast.FunctionDef)}
    required_methods = {
        "_setup_scene",
        "_pre_physics_step",
        "_apply_action",
        "_get_observations",
        "_get_rewards",
        "_get_dones",
        "_reset_idx",
    }
    return {
        "direct_env_class_present": "AllGaitsGo2DirectEnv" in classes,
        "required_methods_present": required_methods.issubset(methods),
        "cfg_class_present": "class AllGaitsGo2DirectEnvCfg" in cfg_source,
        "cpu_device_configured": "device=\"cpu\"" in cfg_source,
        "num_envs_one_configured": "num_envs=1" in cfg_source,
        "joint_position_target_api_used": "set_joint_position_target" in env_source,
        "p6_3_command_path_used": "action_to_safe_joint_command" in env_source,
    }


def build_payload() -> dict[str, Any]:
    action = nominal_action(mu=1.2, omega_hz=2.0)
    model = load_go2_kinematic_model()
    command = action_to_safe_joint_command("trot", action, model=model)
    q = list(nominal_pose_control_order())
    dq = [0.0] * 12
    obs = build_smoke_observation(q=q, dq=dq, last_action=action, gait_id=2.0)
    limits = joint_limits_by_name(model)
    lower = [limits[name].lower for name in GO2_CONTROL_JOINT_ORDER]
    upper = [limits[name].upper for name in GO2_CONTROL_JOINT_ORDER]
    reward = compute_smoke_reward(
        action=action,
        q_actual=q,
        q_cmd=command.q_cmd_control_order,
        joint_lower=lower,
        joint_upper=upper,
        step_count=1,
        previous_step_count=0,
        reset_success=True,
        command_applied=True,
    )
    termination = check_smoke_termination(
        step_count=RL_ENV_SPEC.max_episode_steps,
        max_episode_steps=RL_ENV_SPEC.max_episode_steps,
        action=action,
        q_actual=q,
        dq_actual=dq,
        q_cmd=command.q_cmd_control_order,
        reward=reward.reward,
        joint_lower=lower,
        joint_upper=upper,
        command_path_failed=not command.command_path_success,
    )
    validate_trainer_runtime_policy(
        cpu_only=True,
        parent_child=True,
        timeout_sec=TRAINER_RUNTIME_POLICY.max_reset_step_timeout_sec,
        num_envs=1,
        env_steps=RL_ENV_SPEC.max_episode_steps,
        optimizer=False,
        ppo_update=False,
        checkpoint=False,
    )
    registration = build_trainer_registration_payload()
    rsl_cfg = build_rsl_rl_config_payload()
    source_checks = _direct_source_checks()
    no_claim = not any(
        [
            registration["performance_claim"],
            registration["convergence_claim"],
            registration["gait_learning_claim"],
            registration["cot_claim"],
            registration["paper_result_claim"],
            registration["strict_reproduction"],
        ]
    )
    checks = {
        "task_name_valid": registration["task_id"] == "AllGaits-Go2-RL-Smoke-v0",
        "action_spec_valid": DEFAULT_ACTION_SPEC.action_dim == 8 and len(action) == 8,
        "observation_spec_valid": bool(obs.shape == (48,) and np.all(np.isfinite(obs))),
        "reward_finite": bool(reward.reward_finite and reward.reward_valid),
        "termination_checked": bool(termination.termination_checked),
        "runtime_policy_validated": True,
        "registration_metadata_valid": registration["trainer_compatible"] is True,
        "rsl_rl_config_metadata_valid": rsl_cfg["max_iterations"] == 1 and rsl_cfg["device"] == "cpu",
        "no_performance_claim_labels": no_claim,
        **source_checks,
    }
    status = "passed" if all(checks.values()) else "failed"
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "checks": checks,
        "task_id": registration["task_id"],
        "registration": registration,
        "rsl_rl_config": rsl_cfg,
        "action_spec": {
            "action_dim": 8,
            "description": "a=[mu, omega] in R^8",
            "action": [float(v) for v in action],
        },
        "observation_spec": RL_ENV_SPEC.to_dict(),
        "observation_finite": bool(np.all(np.isfinite(obs))),
        "command_path": command.to_dict(),
        "reward": reward.to_dict(),
        "reward_boundary": REWARD_BOUNDARY,
        "termination": termination.to_dict(),
        "runtime_policy": TRAINER_RUNTIME_POLICY.to_dict(),
        "control_joint_order": list(GO2_CONTROL_JOINT_ORDER),
        "required_raw_movable_joint_reorder": list(CONTROL_TO_NORMALIZED_URDF_INDICES),
        "normal_import_launches_isaac": False,
        "training_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
        "real_robot_control": False,
        "performance_claim": False,
        "convergence_claim": False,
        "gait_learning_claim": False,
        "cot_claim": False,
        "paper_result_claim": False,
        "strict_reproduction": False,
    }


def main() -> int:
    payload = build_payload()
    report_dir = _workspace_root() / "reports/p6_4_1"
    log_dir = _workspace_root() / "logs/p6_4_1"
    _write_json(report_dir / "trainer_env_static_smoke.json", payload)
    _write_markdown(report_dir / "trainer_env_static_smoke.md", payload)
    _write_json(log_dir / "trainer_env_static_smoke.log", payload)
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
