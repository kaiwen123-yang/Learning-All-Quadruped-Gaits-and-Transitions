import numpy as np

from allgaits.gaits import GAIT_TIMINGS, LEGS, gait_names, phase_bias_matrix


def test_gait_names_and_leg_order():
    assert LEGS == ("FR", "FL", "HR", "HL")
    assert set(gait_names()) == {
        "walk",
        "amble",
        "trot",
        "pace",
        "bound",
        "pronk",
        "canter",
        "transverse_gallop",
        "rotary_gallop",
    }


def test_all_phase_matrices_are_4x4_skew_symmetric():
    for name in GAIT_TIMINGS:
        phi = phase_bias_matrix(name)
        assert phi.shape == (4, 4)
        assert np.allclose(np.diag(phi), 0.0)
        assert np.allclose(phi, -phi.T)


def test_trot_diagonal_pairs_share_phase():
    phi = phase_bias_matrix("trot")
    assert np.isclose(phi[0, 3], 0.0)
    assert np.isclose(phi[1, 2], 0.0)
