"""Runtime boundary helpers for trainer-compatible reset/step smoke."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC, RL_TASK_ID


@dataclass(frozen=True)
class TrainerRuntimePolicy:
    task_id: str = RL_TASK_ID
    cpu_only: bool = True
    parent_child_isolation: bool = True
    timeout_required: bool = True
    max_reset_step_timeout_sec: int = 1200
    max_rsl_rl_discovery_timeout_sec: int = 600
    max_num_envs: int = 1
    max_episode_steps: int = RL_ENV_SPEC.max_episode_steps
    max_iterations: int = 1
    gpu_reset_allowed: bool = False
    optimizer_allowed: bool = False
    ppo_update_allowed: bool = False
    training_allowed_this_round: bool = False
    checkpoint_allowed_this_round: bool = False
    video_allowed: bool = False
    real_robot_control_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


TRAINER_RUNTIME_POLICY = TrainerRuntimePolicy()


def validate_trainer_runtime_policy(
    *,
    cpu_only: bool,
    parent_child: bool,
    timeout_sec: int,
    num_envs: int = 1,
    env_steps: int = RL_ENV_SPEC.max_episode_steps,
    optimizer: bool = False,
    ppo_update: bool = False,
    checkpoint: bool = False,
    gpu_reset: bool = False,
    real_robot_control: bool = False,
) -> None:
    policy = TRAINER_RUNTIME_POLICY
    if not cpu_only:
        raise ValueError("trainer env smoke must use CPU-only simulation")
    if not parent_child:
        raise ValueError("trainer env smoke must use parent/child isolation")
    if timeout_sec <= 0 or timeout_sec > policy.max_reset_step_timeout_sec:
        raise ValueError("trainer env smoke timeout exceeds P6.4.1 bound")
    if num_envs != policy.max_num_envs:
        raise ValueError("trainer env smoke is limited to num_envs=1")
    if env_steps < 1 or env_steps > policy.max_episode_steps:
        raise ValueError("trainer env smoke is limited to 1..20 steps")
    if optimizer:
        raise ValueError("optimizer is forbidden in P6.4.1")
    if ppo_update:
        raise ValueError("PPO update is forbidden in P6.4.1")
    if checkpoint:
        raise ValueError("checkpoint creation is forbidden in P6.4.1")
    if gpu_reset:
        raise ValueError("GPU reset path is unresolved and forbidden")
    if real_robot_control:
        raise ValueError("real robot control is forbidden")
