"""Runtime safety policy for Isaac Lab and training smoke gates."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class RuntimePolicy:
    cpu_only_simulation_required: bool = True
    gpu_reset_status: str = "unresolved_blocked_at_reset_after_physx_gpu_pipeline_warnings"
    parent_child_isolation_required: bool = True
    close_returned_known_value: bool = False
    real_robot_control_allowed: bool = False
    paper_scale_training_allowed: bool = False
    max_asset_smoke_timeout_sec: int = 600
    max_open_loop_smoke_timeout_sec: int = 600
    max_official_training_timeout_sec: int = 1200
    max_micro_training_timeout_sec: int = 1800
    max_micro_training_num_envs: int = 4
    max_micro_training_iterations: int = 2

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


RUNTIME_POLICY = RuntimePolicy()


def validate_micro_training_limits(num_envs: int, max_iterations: int, timeout_sec: int) -> None:
    if num_envs > RUNTIME_POLICY.max_micro_training_num_envs:
        raise ValueError("num_envs exceeds micro-training smoke limit")
    if max_iterations > RUNTIME_POLICY.max_micro_training_iterations:
        raise ValueError("max_iterations exceeds micro-training smoke limit")
    if timeout_sec > RUNTIME_POLICY.max_micro_training_timeout_sec:
        raise ValueError("timeout exceeds micro-training smoke limit")


def require_cpu_parent_child_policy(cpu_only: bool, parent_child: bool, timeout_sec: int) -> None:
    if RUNTIME_POLICY.cpu_only_simulation_required and not cpu_only:
        raise ValueError("CPU-only simulation is required")
    if RUNTIME_POLICY.parent_child_isolation_required and not parent_child:
        raise ValueError("parent/child process isolation is required")
    if timeout_sec <= 0:
        raise ValueError("timeout must be positive")
