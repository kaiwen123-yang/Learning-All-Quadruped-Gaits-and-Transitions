import pytest

from allgaits.isaaclab_port.rl_runtime_boundary import (
    RL_SMOKE_RUNTIME_POLICY,
    validate_rl_runtime_boundary,
)


def test_rl_runtime_boundary_accepts_only_p6_4_safe_limits():
    validate_rl_runtime_boundary(
        cpu_only=True,
        parent_child=True,
        timeout_sec=900,
        num_envs=1,
        max_iterations=1,
        env_steps=20,
    )
    assert RL_SMOKE_RUNTIME_POLICY.max_num_envs == 1
    assert RL_SMOKE_RUNTIME_POLICY.max_iterations == 1
    assert RL_SMOKE_RUNTIME_POLICY.gpu_reset_allowed is False
    assert RL_SMOKE_RUNTIME_POLICY.real_robot_control_allowed is False


def test_rl_runtime_boundary_fails_closed():
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=False, parent_child=True, timeout_sec=900)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=False, timeout_sec=900)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=True, timeout_sec=900, num_envs=2)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=True, timeout_sec=900, max_iterations=2)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=True, timeout_sec=900, env_steps=21)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=True, timeout_sec=900, gpu_reset=True)
    with pytest.raises(ValueError):
        validate_rl_runtime_boundary(cpu_only=True, parent_child=True, timeout_sec=900, real_robot_control=True)
