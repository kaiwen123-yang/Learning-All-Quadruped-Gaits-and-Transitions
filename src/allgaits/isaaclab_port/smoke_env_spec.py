"""Static smoke-env specification for AllGaits-Go2 task registration."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .go2_asset_config import GO2_ASSET_CONFIG, Go2AssetConfig
from .task_config import TASK_CONFIG, AllGaitsGo2SmokeTaskConfig


@dataclass(frozen=True)
class SmokeEnvSpec:
    task_config: AllGaitsGo2SmokeTaskConfig = TASK_CONFIG
    asset_config: Go2AssetConfig = GO2_ASSET_CONFIG
    imports_isaac_runtime: bool = False
    calls_gym_make: bool = False
    launches_training: bool = False
    sends_joint_commands: bool = False
    registration_mode: str = "static_metadata_only"

    def to_dict(self) -> dict[str, object]:
        payload = asdict(self)
        payload["task_config"] = self.task_config.to_dict()
        payload["asset_config"] = self.asset_config.to_dict()
        return payload


SMOKE_ENV_SPEC = SmokeEnvSpec()


def reset_step_decision() -> dict[str, object]:
    return {
        "allgaits_go2_reset_step_smoke": "skipped_no_ik_pd_command_path",
        "reason": TASK_CONFIG.reason,
        "asset_only_reset_step_available": True,
        "allgaits_commanded_reset_step_allowed": False,
    }
