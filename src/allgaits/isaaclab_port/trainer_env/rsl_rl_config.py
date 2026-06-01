"""Static RSL-RL config metadata for the P6.4.1 no-training smoke gate."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC, RL_TASK_ID


@dataclass(frozen=True)
class RslRlSmokeConfigMetadata:
    task_id: str = RL_TASK_ID
    config_class: str = "AllGaitsGo2PPORunnerCfg"
    config_entry_point: str = (
        "allgaits.isaaclab_port.trainer_env.allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg"
    )
    backend: str = "rsl_rl"
    action_dim: int = RL_ENV_SPEC.action_dim
    observation_dim: int = RL_ENV_SPEC.observation_dim
    num_steps_per_env: int = 8
    max_iterations: int = 1
    save_interval: int = 1000000
    experiment_name: str = "allgaits_go2_trainer_compatible_smoke"
    device: str = "cpu"
    logger: str = "tensorboard"
    resume: bool = False
    clip_actions: float | None = None
    obs_groups_policy: tuple[str, ...] = ("policy",)
    obs_groups_critic: tuple[str, ...] = ("policy",)
    no_training_this_round: bool = True
    no_ppo_update_this_round: bool = True
    no_checkpoint_this_round: bool = True
    performance_claim: bool = False
    convergence_claim: bool = False
    gait_learning_claim: bool = False
    cot_claim: bool = False
    paper_result_claim: bool = False
    strict_reproduction: bool = False
    real_robot_control_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["obs_groups"] = {
            "policy": list(self.obs_groups_policy),
            "critic": list(self.obs_groups_critic),
        }
        return data


RSL_RL_SMOKE_CONFIG_METADATA = RslRlSmokeConfigMetadata()


def build_rsl_rl_config_payload() -> dict[str, object]:
    return RSL_RL_SMOKE_CONFIG_METADATA.to_dict()
