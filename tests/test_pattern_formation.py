import numpy as np

from allgaits.pattern_formation import PatternFormationConfig, foot_trajectory


def test_foot_trajectory_shape():
    r = np.ones((10, 4))
    theta = np.zeros((10, 4))
    feet = foot_trajectory(r, theta)
    assert feet.shape == (10, 4, 2)


def test_swing_and_stance_branches():
    cfg = PatternFormationConfig(h=1.0, gc=0.2, gp=0.1)
    r = np.ones((2, 1))
    theta = np.array([[np.pi / 2.0], [3.0 * np.pi / 2.0]])
    feet = foot_trajectory(r, theta, cfg)
    assert np.isclose(feet[0, 0, 1], -0.8)
    assert np.isclose(feet[1, 0, 1], -1.1)
