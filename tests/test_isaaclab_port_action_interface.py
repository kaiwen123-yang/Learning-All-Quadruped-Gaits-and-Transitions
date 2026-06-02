import math

import numpy as np
import pytest

from allgaits.isaaclab_port.action_interface import (
    ActionSpec,
    clip_action_to_spec,
    nominal_action,
    omega_hz_to_rad_per_sec,
    split_action,
    validate_action,
)


def test_action_interface_splits_mu_and_omega_hz():
    action = np.array([1.0, 1.2, 1.5, 2.0, 0.0, 2.0, 4.0, 8.0])
    mu, omega = split_action(action)
    assert mu.tolist() == [1.0, 1.2, 1.5, 2.0]
    assert omega.tolist() == [0.0, 2.0, 4.0, 8.0]


def test_action_validation_fails_closed():
    with pytest.raises(ValueError):
        validate_action([1.0] * 7)
    with pytest.raises(ValueError):
        validate_action([0.5, 1.2, 1.5, 2.0, 0.0, 2.0, 4.0, 8.0])
    with pytest.raises(ValueError):
        validate_action([1.0, 1.2, 1.5, 2.0, 0.0, 2.0, 4.0, 9.0])


def test_clip_action_to_spec_keeps_strict_validator_separate():
    raw_action = np.array([-1.0, 1.2, 3.0, 2.0, -0.5, 2.0, 9.0, 8.0])
    clipped = clip_action_to_spec(raw_action)
    assert clipped.tolist() == [1.0, 1.2, 2.0, 2.0, 0.0, 2.0, 8.0, 8.0]
    assert validate_action(clipped).tolist() == clipped.tolist()
    with pytest.raises(ValueError):
        validate_action(raw_action)


def test_nominal_action_and_hz_conversion():
    action = nominal_action(mu=1.2, omega_hz=2.0)
    assert action.shape == (ActionSpec().action_dim,)
    assert omega_hz_to_rad_per_sec([2.0]).tolist() == [4.0 * math.pi]
