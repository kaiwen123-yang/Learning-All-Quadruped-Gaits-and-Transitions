"""Static task registration metadata for the P6.4 RL smoke task."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .rl_env_spec import RL_ENV_SPEC, RL_TASK_ID


@dataclass(frozen=True)
class RLSmokeRegistration:
    task_id: str = RL_TASK_ID
    entry_point: str = "allgaits.isaaclab_port.rl_env_spec:RL_ENV_SPEC"
    disable_env_checker: bool = True
    static_only: bool = True
    imports_isaac_runtime: bool = False
    launches_training: bool = False
    action_dim: int = RL_ENV_SPEC.action_dim
    observation_dim: int = RL_ENV_SPEC.observation_dim
    performance_claim: bool = False
    paper_result_claim: bool = False
    real_robot_control_allowed: bool = False

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


RL_SMOKE_REGISTRATION = RLSmokeRegistration()


def build_registration_payload() -> dict[str, object]:
    return RL_SMOKE_REGISTRATION.to_dict()


def register_static_stub() -> None:
    """Register a static gymnasium stub only when explicitly requested."""

    import gymnasium as gym

    gym.register(
        id=RL_SMOKE_REGISTRATION.task_id,
        entry_point=RL_SMOKE_REGISTRATION.entry_point,
        disable_env_checker=RL_SMOKE_REGISTRATION.disable_env_checker,
    )
