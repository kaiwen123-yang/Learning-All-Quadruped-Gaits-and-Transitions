"""Static AllGaits-Go2 smoke task configuration."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .action_interface import ActionSpec, DEFAULT_ACTION_SPEC
from .runtime_policy import RuntimePolicy, RUNTIME_POLICY


TASK_ID = "AllGaits-Go2-Smoke-v0"


@dataclass(frozen=True)
class AllGaitsGo2SmokeTaskConfig:
    task_id: str = TASK_ID
    route: str = "Isaac Lab + Unitree Go2 engineering port"
    action_spec: ActionSpec = DEFAULT_ACTION_SPEC
    runtime_policy: RuntimePolicy = RUNTIME_POLICY
    command_path_ready: bool = False
    training_allowed: bool = False
    reset_step_smoke_allowed: bool = False
    reason: str = "no validated IK/PD action-to-joint command path"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


TASK_CONFIG = AllGaitsGo2SmokeTaskConfig()
