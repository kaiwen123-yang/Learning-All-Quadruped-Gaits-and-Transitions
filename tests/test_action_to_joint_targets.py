from __future__ import annotations

from allgaits.gaits import gait_names
from allgaits.isaaclab_port.action_to_joint_targets import action_to_joint_targets
from allgaits.isaaclab_port.joint_order import CONTROL_TO_NORMALIZED_URDF_INDICES
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model_from_string

from go2_kinematics_fixture import minimal_go2_urdf


def test_action_to_joint_targets_passes_all_gaits_offline() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())

    for gait in gait_names():
        result = action_to_joint_targets(gait, model=model)
        assert result.success, (gait, result.messages)
        assert len(result.q_des_allgaits_internal_order) == 12
        assert len(result.q_des_go2_control_order) == 12
        assert len(result.q_des_normalized_urdf_order) == 12
        assert not result.sends_joint_commands
        assert not result.imports_isaac_runtime
        expected_normalized = tuple(result.q_des_go2_control_order[index] for index in CONTROL_TO_NORMALIZED_URDF_INDICES)
        assert result.q_des_normalized_urdf_order == expected_normalized
