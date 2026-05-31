from __future__ import annotations

import sys

from allgaits.isaaclab_port.command_path import run_command_path_dryrun
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model_from_string

from go2_kinematics_fixture import minimal_go2_urdf


def test_command_path_dryrun_is_offline_only() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())

    report = run_command_path_dryrun("trot", model=model)

    assert report.command_path_ready_offline
    assert not report.sends_joint_commands
    assert not report.sends_torque_commands
    assert not report.imports_isaac_runtime
    assert not report.launches_training
    assert "isaaclab" not in sys.modules
    assert "isaacsim" not in sys.modules
