"""Optional Gymnasium registration metadata for the AllGaits-Go2 smoke task.

This module is intentionally import-safe: it does not import Isaac Lab, does not
launch Omniverse, and does not call gymnasium unless `register_static_stub()` is
called explicitly by a future gated runtime path.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .task_config import TASK_CONFIG, TASK_ID


@dataclass(frozen=True)
class TaskRegistrationSpec:
    task_id: str = TASK_ID
    entry_point: str = "allgaits.isaaclab_port.smoke_env_spec:SMOKE_ENV_SPEC"
    disable_env_checker: bool = True
    static_only: bool = True
    command_path_ready: bool = False
    training_allowed: bool = False
    reason: str = "static metadata stub only; no Isaac Lab environment class is registered for runtime use"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


REGISTRATION_SPEC = TaskRegistrationSpec()


def registration_payload() -> dict[str, object]:
    payload = REGISTRATION_SPEC.to_dict()
    payload["task_config"] = TASK_CONFIG.to_dict()
    return payload


def register_static_stub() -> str:
    """Register the static metadata id with Gymnasium only when explicitly asked.

    The registered entry point is metadata, not a runnable Isaac Lab Env. Normal
    tests should validate `registration_payload()` and should not call this.
    """

    import gymnasium as gym

    if REGISTRATION_SPEC.task_id not in gym.registry:
        gym.register(
            id=REGISTRATION_SPEC.task_id,
            entry_point=REGISTRATION_SPEC.entry_point,
            disable_env_checker=REGISTRATION_SPEC.disable_env_checker,
            kwargs={"static_only": True},
        )
    return REGISTRATION_SPEC.task_id
