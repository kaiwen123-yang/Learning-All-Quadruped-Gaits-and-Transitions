import numpy as np
import pytest

from allgaits.isaaclab_port.rl_action_adapter import action_to_safe_joint_command, blend_to_runtime_delta
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model_from_string

from go2_kinematics_fixture import minimal_go2_urdf


def test_blend_to_runtime_delta_caps_motion():
    q_neutral = np.zeros(12)
    q_des = np.ones(12) * 0.2
    q_cmd, alpha, raw_max = blend_to_runtime_delta(q_neutral, q_des, 0.03)
    assert raw_max == pytest.approx(0.2)
    assert 0.0 < alpha < 1.0
    assert float(np.max(np.abs(q_cmd - q_neutral))) <= 0.03


def test_rl_action_adapter_preserves_allgaits_action_and_joint_order():
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    action = [1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]
    result = action_to_safe_joint_command("trot", action, model=model)
    assert result.command_path_success is True
    assert result.joint_limits_validated is True
    assert result.action == tuple(action)
    assert len(result.q_cmd_control_order) == 12
    assert len(result.q_cmd_urdf_order) == 12
    assert result.runtime_max_delta_rad <= 0.03
    assert result.imports_isaac_runtime is False


def test_rl_action_adapter_rejects_invalid_action_shape():
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    with pytest.raises(ValueError):
        action_to_safe_joint_command("trot", [1.2] * 7, model=model)
