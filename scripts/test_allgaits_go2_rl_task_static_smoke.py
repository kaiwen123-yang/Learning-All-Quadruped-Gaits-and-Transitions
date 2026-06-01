#!/usr/bin/env python3
"""Static P6.4 AllGaits-Go2 RL task smoke without Isaac runtime or trainer imports."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys
from typing import Any

import numpy as np


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import workspace_subdir
from allgaits.isaaclab_port.action_interface import DEFAULT_ACTION_SPEC, nominal_action
from allgaits.isaaclab_port.joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, GO2_CONTROL_JOINT_ORDER
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.rl_action_adapter import action_to_safe_joint_command
from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC
from allgaits.isaaclab_port.rl_observation import build_smoke_observation
from allgaits.isaaclab_port.rl_registration import build_registration_payload
from allgaits.isaaclab_port.rl_reward import REWARD_BOUNDARY, compute_smoke_reward
from allgaits.isaaclab_port.rl_runtime_boundary import RL_SMOKE_RUNTIME_POLICY, validate_rl_runtime_boundary
from allgaits.isaaclab_port.rl_task_config import RL_SMOKE_TASK_CONFIG
from allgaits.isaaclab_port.rl_termination import check_smoke_termination
from allgaits.isaaclab_port.safety_limits import joint_limits_by_name, nominal_pose_control_order


def _write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _write_markdown(path: Path, payload: dict[str, Any]) -> None:
    lines = [
        "# AllGaits-Go2 RL Task Static Smoke P6.4",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- task_id: `{payload['task_id']}`",
        f"- action_dim: `{payload['action_spec']['action_dim']}`",
        f"- observation_dim: `{payload['observation_spec']['observation_dim']}`",
        f"- reward_finite: `{payload['reward']['reward_finite']}`",
        f"- termination_checked: `{payload['termination']['termination_checked']}`",
        f"- runtime_policy_validated: `{payload['runtime_policy_validated']}`",
        f"- command_path_success: `{payload['command_path']['command_path_success']}`",
        "",
        "## Boundary",
        "",
        "This static smoke does not import Isaac Lab runtime, does not require trainer backends, does not train, and does not make performance, convergence, gait learning, COT, paper reproduction, or real robot safety claims.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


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
    validate_rl_runtime_boundary(
        cpu_only=True,
        parent_child=True,
        timeout_sec=RL_SMOKE_RUNTIME_POLICY.max_env_reset_step_timeout_sec,
        num_envs=1,
        max_iterations=1,
        env_steps=RL_ENV_SPEC.max_episode_steps,
    )
    registration = build_registration_payload()
    status_checks = {
        "task_name_valid": RL_ENV_SPEC.task_id == "AllGaits-Go2-RL-Smoke-v0",
        "action_spec_valid": DEFAULT_ACTION_SPEC.action_dim == 8 and len(action) == 8,
        "observation_spec_valid": bool(obs.shape == (RL_ENV_SPEC.observation_dim,) and np.all(np.isfinite(obs))),
        "reward_finite": reward.reward_finite and reward.reward_valid,
        "termination_finite_horizon": termination.truncated and not termination.terminated,
        "runtime_policy_validated": True,
        "command_path_success": command.command_path_success,
        "no_performance_claim_labels": not any(
            [
                RL_ENV_SPEC.performance_claim,
                RL_ENV_SPEC.convergence_claim,
                RL_ENV_SPEC.gait_learning_claim,
                RL_ENV_SPEC.cot_claim,
                RL_ENV_SPEC.paper_result_claim,
                RL_ENV_SPEC.strict_reproduction,
            ]
        ),
    }
    status = "passed" if all(status_checks.values()) else "failed"
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "checks": status_checks,
        "task_id": RL_ENV_SPEC.task_id,
        "registration": registration,
        "task_config": RL_SMOKE_TASK_CONFIG.to_dict(),
        "action_spec": {
            "action_dim": DEFAULT_ACTION_SPEC.action_dim,
            "mu_min": DEFAULT_ACTION_SPEC.mu_min,
            "mu_max": DEFAULT_ACTION_SPEC.mu_max,
            "omega_hz_min": DEFAULT_ACTION_SPEC.omega_hz_min,
            "omega_hz_max": DEFAULT_ACTION_SPEC.omega_hz_max,
            "action": [float(v) for v in action],
            "description": "a=[mu, omega] in R^8",
        },
        "observation_spec": RL_ENV_SPEC.to_dict(),
        "observation_finite": bool(np.all(np.isfinite(obs))),
        "command_path": command.to_dict(),
        "reward": reward.to_dict(),
        "reward_boundary": REWARD_BOUNDARY,
        "termination": termination.to_dict(),
        "runtime_policy": RL_SMOKE_RUNTIME_POLICY.to_dict(),
        "runtime_policy_validated": True,
        "control_joint_order": list(GO2_CONTROL_JOINT_ORDER),
        "required_raw_movable_joint_reorder": list(CONTROL_TO_NORMALIZED_URDF_INDICES),
        "imports_isaac_runtime": False,
        "requires_trainer_backend": False,
        "training_run": False,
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
    report_dir = workspace_subdir("reports/p6_4")
    json_path = report_dir / "allgaits_go2_rl_task_static_smoke.json"
    md_path = report_dir / "allgaits_go2_rl_task_static_smoke.md"
    _write_json(json_path, payload)
    _write_markdown(md_path, payload)
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
