import numpy as np

from allgaits.cpg import simulate
from allgaits.gaits import phase_bias_matrix


def test_cpg_simulation_no_nan_and_advances():
    result = simulate(phase_bias_matrix("trot"), seconds=0.05, dt=0.001, method="euler")
    assert result["r"].shape == (51, 4)
    assert result["theta"].shape == (51, 4)
    assert np.isfinite(result["r"]).all()
    assert np.isfinite(result["theta"]).all()
    assert np.any(np.abs(result["theta"][-1] - result["theta"][0]) > 0.01)


def test_cpg_rk4_runs():
    result = simulate(phase_bias_matrix("pace"), seconds=0.02, dt=0.001, method="rk4")
    assert np.isfinite(result["theta"]).all()
