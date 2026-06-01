"""Static RL smoke environment specification for the Isaac Lab Go2 port."""

from __future__ import annotations

from dataclasses import asdict, dataclass


RL_TASK_ID = "AllGaits-Go2-RL-Smoke-v0"


@dataclass(frozen=True)
class ObservationComponent:
    name: str
    dim: int
    description: str


OBSERVATION_COMPONENTS: tuple[ObservationComponent, ...] = (
    ObservationComponent("q", 12, "Go2 joint positions in control order"),
    ObservationComponent("dq", 12, "Go2 joint velocities in control order"),
    ObservationComponent("last_action", 8, "AllGaits policy action a=[mu, omega]"),
    ObservationComponent("cpg_r", 4, "CPG amplitude summary ordered FR, FL, HR, HL"),
    ObservationComponent("cpg_r_dot", 4, "CPG amplitude derivative summary"),
    ObservationComponent("cpg_theta", 4, "CPG phase summary"),
    ObservationComponent("command_velocity_placeholder", 3, "zero placeholder for future command velocity"),
    ObservationComponent("gait_id", 1, "static smoke gait identifier"),
)


@dataclass(frozen=True)
class RLEnvSpec:
    task_id: str = RL_TASK_ID
    route: str = "Isaac Lab + Unitree Go2 engineering port"
    action_description: str = "a=[mu, omega] in R^8, ordered [FR, FL, HR, HL]"
    action_dim: int = 8
    observation_components: tuple[ObservationComponent, ...] = OBSERVATION_COMPONENTS
    max_episode_steps: int = 20
    default_gait: str = "trot"
    command_path: str = "P6.3 bounded CPG -> IK -> joint position target path"
    reward_scope: str = "smoke_only_not_paper_reward"
    strict_reproduction: bool = False
    paper_result_claim: bool = False
    performance_claim: bool = False
    convergence_claim: bool = False
    gait_learning_claim: bool = False
    cot_claim: bool = False
    real_robot_control_allowed: bool = False
    imports_isaac_runtime: bool = False
    requires_trainer_backend_for_import: bool = False

    @property
    def observation_dim(self) -> int:
        return sum(component.dim for component in self.observation_components)

    def to_dict(self) -> dict[str, object]:
        data = asdict(self)
        data["observation_dim"] = self.observation_dim
        return data


RL_ENV_SPEC = RLEnvSpec()
