"""Gymnasium registration metadata for the P6.4.1 trainer-compatible smoke env."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC, RL_TASK_ID


ENV_ENTRY_POINT = "allgaits.isaaclab_port.trainer_env.allgaits_go2_direct_env:AllGaitsGo2DirectEnv"
ENV_CFG_ENTRY_POINT = (
    "allgaits.isaaclab_port.trainer_env.allgaits_go2_direct_env_cfg:AllGaitsGo2DirectEnvCfg"
)
RSL_RL_CFG_ENTRY_POINT = (
    "allgaits.isaaclab_port.trainer_env.allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg"
)


@dataclass(frozen=True)
class TrainerEnvRegistration:
    task_id: str = RL_TASK_ID
    entry_point: str = ENV_ENTRY_POINT
    env_cfg_entry_point: str = ENV_CFG_ENTRY_POINT
    rsl_rl_cfg_entry_point: str = RSL_RL_CFG_ENTRY_POINT
    action_dim: int = RL_ENV_SPEC.action_dim
    observation_dim: int = RL_ENV_SPEC.observation_dim
    action_description: str = RL_ENV_SPEC.action_description
    recommended_env_type: str = "DirectRLEnv"
    static_only: bool = False
    trainer_compatible: bool = True
    imports_isaac_runtime_at_package_import: bool = False
    launches_training: bool = False
    launches_isaac_runtime_on_registration_import: bool = False
    max_num_envs: int = 1
    max_iterations: int = 1
    max_env_steps: int = RL_ENV_SPEC.max_episode_steps
    no_checkpoint: bool = True
    no_optimizer: bool = True
    no_ppo_update: bool = True
    performance_claim: bool = False
    convergence_claim: bool = False
    gait_learning_claim: bool = False
    cot_claim: bool = False
    paper_result_claim: bool = False
    strict_reproduction: bool = False
    real_robot_control_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


TRAINER_ENV_REGISTRATION = TrainerEnvRegistration()


def build_trainer_registration_payload() -> dict[str, object]:
    payload = TRAINER_ENV_REGISTRATION.to_dict()
    payload["gym_kwargs"] = {
        "env_cfg_entry_point": ENV_CFG_ENTRY_POINT,
        "rsl_rl_cfg_entry_point": RSL_RL_CFG_ENTRY_POINT,
    }
    return payload


def register_allgaits_go2_trainer_env() -> str:
    """Register the trainer-compatible task with Gymnasium.

    Importing this function is Isaac-free. Calling it imports only gymnasium and
    registers string entry points; it does not import the runtime env class.
    """

    import gymnasium as gym

    registry = getattr(gym.envs.registration, "registry", {})
    if TRAINER_ENV_REGISTRATION.task_id not in registry:
        gym.register(
            id=TRAINER_ENV_REGISTRATION.task_id,
            entry_point=TRAINER_ENV_REGISTRATION.entry_point,
            disable_env_checker=True,
            kwargs={
                "env_cfg_entry_point": TRAINER_ENV_REGISTRATION.env_cfg_entry_point,
                "rsl_rl_cfg_entry_point": TRAINER_ENV_REGISTRATION.rsl_rl_cfg_entry_point,
            },
        )
    return TRAINER_ENV_REGISTRATION.task_id
