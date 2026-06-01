"""P6.4 runtime boundary for AllGaits-Go2 RL smoke commands."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class RLSmokeRuntimePolicy:
    cpu_only_simulation_required: bool = True
    parent_child_isolation_required: bool = True
    timeout_required: bool = True
    gpu_reset_allowed: bool = False
    real_robot_control_allowed: bool = False
    paper_scale_training_allowed: bool = False
    max_env_reset_step_timeout_sec: int = 900
    max_micro_training_timeout_sec: int = 1800
    max_num_envs: int = 1
    max_iterations: int = 1
    max_env_smoke_steps: int = 20
    close_hang_control: str = "parent process group termination after child JSON is written"
    gpu_reset_status: str = "unresolved"

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


RL_SMOKE_RUNTIME_POLICY = RLSmokeRuntimePolicy()


def validate_rl_runtime_boundary(
    *,
    cpu_only: bool,
    parent_child: bool,
    timeout_sec: int,
    num_envs: int = 1,
    max_iterations: int = 1,
    env_steps: int = 20,
    gpu_reset: bool = False,
    real_robot_control: bool = False,
    policy: RLSmokeRuntimePolicy = RL_SMOKE_RUNTIME_POLICY,
) -> None:
    if policy.cpu_only_simulation_required and not cpu_only:
        raise ValueError("CPU-only simulation is required for P6.4 RL smoke")
    if policy.parent_child_isolation_required and not parent_child:
        raise ValueError("parent/child isolation is required for P6.4 RL smoke")
    if policy.timeout_required and timeout_sec <= 0:
        raise ValueError("timeout must be positive")
    if timeout_sec > policy.max_micro_training_timeout_sec:
        raise ValueError("timeout exceeds P6.4 micro-training smoke limit")
    if num_envs > policy.max_num_envs:
        raise ValueError("num_envs exceeds P6.4 limit")
    if max_iterations > policy.max_iterations:
        raise ValueError("max_iterations exceeds P6.4 limit")
    if env_steps > policy.max_env_smoke_steps:
        raise ValueError("env_steps exceeds P6.4 reset/step smoke limit")
    if gpu_reset or not policy.gpu_reset_allowed and gpu_reset:
        raise ValueError("GPU reset path is not allowed")
    if real_robot_control or not policy.real_robot_control_allowed and real_robot_control:
        raise ValueError("real robot control is forbidden")
