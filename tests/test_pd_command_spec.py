from __future__ import annotations

import numpy as np

from allgaits.isaaclab_port.pd_command import DEFAULT_PD_COMMAND_SPEC, preview_pd_torque


def test_pd_command_spec_is_metadata_only_by_default() -> None:
    assert not DEFAULT_PD_COMMAND_SPEC.sends_torque_commands
    assert not DEFAULT_PD_COMMAND_SPEC.real_robot_control_allowed
    assert not DEFAULT_PD_COMMAND_SPEC.torque_level_controller_validated


def test_pd_torque_preview_matches_formula_without_sending_command() -> None:
    tau = preview_pd_torque([0.1, 0.2], [0.0, 0.1], spec=DEFAULT_PD_COMMAND_SPEC)

    np.testing.assert_allclose(tau, [2.0, 2.0])
