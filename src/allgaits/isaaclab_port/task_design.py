"""Static task-design metadata for the Isaac Lab Go2 engineering port."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class TaskDesign:
    task_name: str = "AllGaits-Go2-Smoke-v0"
    route: str = "Isaac Lab + Unitree Go2 engineering port"
    strict_reproduction: bool = False
    environment_registered: bool = False
    sends_joint_commands: bool = False
    training_launcher_included: bool = False
    ik_pd_controller_status: str = "not_implemented"
    note: str = "Pure metadata skeleton; no Isaac runtime import at module import time."

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


TASK_DESIGN = TaskDesign()
