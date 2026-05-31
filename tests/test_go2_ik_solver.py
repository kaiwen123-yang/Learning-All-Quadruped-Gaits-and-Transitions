from __future__ import annotations

from allgaits.isaaclab_port.ik_solver import solve_leg_ik
from allgaits.isaaclab_port.kinematics import GO2_LEGS, chain_fk, load_go2_kinematic_model_from_string

from go2_kinematics_fixture import minimal_go2_urdf


def test_ik_round_trips_nominal_fk_targets() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    nominal = (0.0, 0.8, -1.5)

    for leg in GO2_LEGS:
        target = chain_fk(model, leg, nominal)
        result = solve_leg_ik(model, leg, target, nominal)
        assert result.success
        assert result.residual_norm <= 1e-7


def test_ik_solves_small_offsets_from_nominal_seed() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    seed = (0.0, 0.8, -1.5)
    target_q = (0.02, 0.82, -1.52)

    for leg in GO2_LEGS:
        target = chain_fk(model, leg, target_q)
        result = solve_leg_ik(model, leg, target, seed, residual_tolerance=1e-5)
        assert result.success
        assert result.residual_norm <= 1e-5
