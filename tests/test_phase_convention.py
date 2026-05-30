import math

import numpy as np

from allgaits.cpg import CPGConfig, CPGOscillator, simulate
from allgaits.gaits import LEGS, phase_bias_matrix, phase_offsets


def test_phase_matrix_shape_diagonal_and_finite():
    for gait_name in ["walk", "amble", "trot", "pace", "bound", "pronk", "canter", "transverse_gallop", "rotary_gallop"]:
        phi = phase_bias_matrix(gait_name)
        assert phi.shape == (4, 4)
        assert np.allclose(np.diag(phi), 0.0)
        assert np.isfinite(phi).all()
        assert np.allclose(phi, -phi.T)


def test_phase_matrix_formula():
    for gait_name in ["trot", "pace", "bound", "pronk"]:
        phases = phase_offsets(gait_name)
        expected = 2.0 * math.pi * (phases[None, :] - phases[:, None])
        assert np.allclose(phase_bias_matrix(gait_name), expected)


def test_relative_phase_sanity_checks():
    trot = phase_offsets("trot")
    assert np.isclose(trot[LEGS.index("FR")], trot[LEGS.index("HL")])
    assert np.isclose(trot[LEGS.index("FL")], trot[LEGS.index("HR")])

    pace = phase_offsets("pace")
    assert np.isclose(pace[LEGS.index("FR")], pace[LEGS.index("HR")])
    assert np.isclose(pace[LEGS.index("FL")], pace[LEGS.index("HL")])

    bound = phase_offsets("bound")
    assert np.isclose(bound[LEGS.index("FR")], bound[LEGS.index("FL")])
    assert np.isclose(bound[LEGS.index("HR")], bound[LEGS.index("HL")])

    pronk = phase_offsets("pronk")
    assert np.allclose(pronk, pronk[0])


def test_cpg_coupling_sign_is_locally_stabilizing():
    phases = phase_offsets("trot")
    theta = 2.0 * math.pi * phases
    theta[0] += 0.01
    oscillator = CPGOscillator(
        phase_bias_matrix("trot"),
        CPGConfig(dt=0.001, coupling_weight=10.0),
        theta0=theta,
    )
    _, _, theta_dot = oscillator._derivatives(
        oscillator.r,
        oscillator.r_dot,
        oscillator.theta,
        np.ones(4),
        np.zeros(4),
    )
    assert theta_dot[0] < 0.0


def test_cpg_smoke_still_finite():
    result = simulate(phase_bias_matrix("trot"), seconds=0.05, dt=0.001)
    assert np.isfinite(result["r"]).all()
    assert np.isfinite(result["theta"]).all()
