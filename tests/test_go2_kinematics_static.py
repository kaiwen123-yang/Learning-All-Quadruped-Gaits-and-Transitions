from __future__ import annotations

import sys

import numpy as np

from allgaits.isaaclab_port.kinematics import GO2_LEGS, chain_fk, load_go2_kinematic_model_from_string

from go2_kinematics_fixture import minimal_go2_urdf


def test_loads_expected_go2_chains_without_isaac_runtime_import() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())

    assert tuple(model.chains) == GO2_LEGS
    for leg in GO2_LEGS:
        chain = model.chains[leg]
        assert chain.movable_joint_names == (f"{leg}_hip_joint", f"{leg}_thigh_joint", f"{leg}_calf_joint")
        assert chain.foot_joint_name == f"{leg}_foot_joint"

    assert "isaaclab" not in sys.modules
    assert "isaacsim" not in sys.modules


def test_chain_fk_returns_finite_foot_positions() -> None:
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())

    for leg in GO2_LEGS:
        foot = chain_fk(model, leg, (0.0, 0.8, -1.5))
        assert foot.shape == (3,)
        assert np.all(np.isfinite(foot))
        assert foot[2] < 0.0
