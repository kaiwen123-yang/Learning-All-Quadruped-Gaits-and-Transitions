import pytest

from allgaits.isaaclab_port.runtime_policy import (
    RUNTIME_POLICY,
    require_cpu_parent_child_policy,
    validate_micro_training_limits,
)
from allgaits.isaaclab_port.task_design import TASK_DESIGN


def test_runtime_policy_encodes_current_gate():
    assert RUNTIME_POLICY.cpu_only_simulation_required is True
    assert RUNTIME_POLICY.parent_child_isolation_required is True
    assert RUNTIME_POLICY.close_returned_known_value is False
    assert RUNTIME_POLICY.real_robot_control_allowed is False
    assert RUNTIME_POLICY.paper_scale_training_allowed is False
    assert RUNTIME_POLICY.gpu_reset_status == "unresolved_blocked_at_reset_after_physx_gpu_pipeline_warnings"


def test_runtime_policy_limits_fail_closed():
    validate_micro_training_limits(num_envs=1, max_iterations=1, timeout_sec=1800)
    require_cpu_parent_child_policy(cpu_only=True, parent_child=True, timeout_sec=600)
    with pytest.raises(ValueError):
        validate_micro_training_limits(num_envs=2, max_iterations=1, timeout_sec=1800)
    with pytest.raises(ValueError):
        validate_micro_training_limits(num_envs=1, max_iterations=2, timeout_sec=1800)
    with pytest.raises(ValueError):
        require_cpu_parent_child_policy(cpu_only=False, parent_child=True, timeout_sec=600)


def test_task_design_is_metadata_only():
    payload = TASK_DESIGN.to_dict()
    assert payload["strict_reproduction"] is False
    assert payload["environment_registered"] is False
    assert payload["sends_joint_commands"] is False
    assert payload["training_launcher_included"] is False
