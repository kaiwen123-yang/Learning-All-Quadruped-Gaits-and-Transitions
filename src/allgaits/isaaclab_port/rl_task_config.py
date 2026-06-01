"""Metadata-only task configuration for the P6.4 AllGaits-Go2 RL smoke."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES, GO2_CONTROL_JOINT_ORDER
from .rl_env_spec import RL_ENV_SPEC, RL_TASK_ID


@dataclass(frozen=True)
class RLSmokeTaskConfig:
    task_id: str = RL_TASK_ID
    prim_path: str = "/World/Go2"
    usd_env: str = "GO2_USD_PATH"
    normalized_urdf_env: str = "NORMALIZED_GO2_URDF"
    default_gait: str = "trot"
    max_runtime_delta_rad: float = 0.03
    max_episode_steps: int = RL_ENV_SPEC.max_episode_steps
    max_num_envs: int = 1
    max_iterations: int = 1
    action_dim: int = RL_ENV_SPEC.action_dim
    observation_dim: int = RL_ENV_SPEC.observation_dim
    control_joint_order: tuple[str, ...] = GO2_CONTROL_JOINT_ORDER
    control_to_normalized_urdf_indices: tuple[int, ...] = CONTROL_TO_NORMALIZED_URDF_INDICES
    command_path_ready: bool = True
    runtime_registration_static_only: bool = True
    imports_isaac_runtime: bool = False
    launches_training_on_import: bool = False
    real_robot_control_allowed: bool = False
    paper_scale_training_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


RL_SMOKE_TASK_CONFIG = RLSmokeTaskConfig()
