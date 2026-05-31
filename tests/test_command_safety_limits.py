from __future__ import annotations

from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model_from_string
from allgaits.isaaclab_port.safety_limits import (
    nominal_pose_control_order,
    validate_control_order_joint_targets,
    validate_nominal_pose,
)

from go2_kinematics_fixture import minimal_go2_urdf


def test_nominal_pose_is_inside_conservative_limits() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())

    result = validate_nominal_pose(model)

    assert result.success
    assert result.min_margin_rad > 0.05


def test_safety_gate_rejects_hard_limit_violation() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    q = list(nominal_pose_control_order())
    q[0] = 2.0

    result = validate_control_order_joint_targets(q, model)

    assert not result.success
    assert any("FR_hip_joint" in violation for violation in result.violations)
