import numpy as np

from allgaits.gaits import FIGURE3_RAW_TIMINGS, LEGS, figure3_phase_vector, gait_names, phase_offsets


EXPECTED_FIGURE3_RAW = {
    "walk": ((0.50, 0.00), (0.25, 0.75)),
    "amble": ((0.50, 0.00), (0.30, 0.80)),
    "trot": ((0.50, 0.00), (0.00, 0.50)),
    "pace": ((0.50, 0.00), (0.50, 0.00)),
    "bound": ((0.00, 0.00), (0.50, 0.50)),
    "pronk": ((0.00, 0.00), (0.00, 0.00)),
    "canter": ((0.70, 0.00), (0.00, 0.30)),
    "transverse_gallop": ((0.50, 0.60), (0.00, 0.10)),
    "rotary_gallop": ((0.60, 0.50), (0.00, 0.10)),
}


def test_all_figure3_gaits_present():
    assert set(gait_names()) == set(EXPECTED_FIGURE3_RAW)
    assert set(FIGURE3_RAW_TIMINGS) == set(EXPECTED_FIGURE3_RAW)
    assert LEGS == ("FR", "FL", "HR", "HL")


def test_figure3_raw_values_match_code_phase_vectors():
    for gait_name, raw in EXPECTED_FIGURE3_RAW.items():
        assert FIGURE3_RAW_TIMINGS[gait_name] == raw
        expected_vector = np.array([raw[0][0], raw[0][1], raw[1][0], raw[1][1]])
        assert figure3_phase_vector(gait_name).shape == (4,)
        assert np.allclose(figure3_phase_vector(gait_name), expected_vector)
        assert np.allclose(phase_offsets(gait_name), expected_vector)
