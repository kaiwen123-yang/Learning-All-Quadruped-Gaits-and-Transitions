import pytest

from allgaits.isaaclab_port.leg_mapping import (
    ALLGAITS_LEG_ORDER,
    ALLGAITS_TO_GO2_LEG_MAP,
    GO2_LEG_ORDER,
    GO2_TO_ALLGAITS_LEG_MAP,
    remap_allgaits_leg_values_to_go2,
    remap_go2_leg_values_to_allgaits,
    to_allgaits_leg,
    to_go2_leg,
    validate_leg_mapping,
)


def test_leg_mapping_constants_match_port_boundary():
    assert ALLGAITS_LEG_ORDER == ("FR", "FL", "HR", "HL")
    assert GO2_LEG_ORDER == ("FR", "FL", "RR", "RL")
    assert ALLGAITS_TO_GO2_LEG_MAP == {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}
    assert GO2_TO_ALLGAITS_LEG_MAP == {"FR": "FR", "FL": "FL", "RR": "HR", "RL": "HL"}
    validate_leg_mapping()


def test_leg_mapping_converts_both_directions():
    assert to_go2_leg("HR") == "RR"
    assert to_go2_leg("HL") == "RL"
    assert to_allgaits_leg("RR") == "HR"
    assert to_allgaits_leg("RL") == "HL"


def test_leg_value_remaps_are_ordered_and_fail_closed():
    assert remap_allgaits_leg_values_to_go2([1, 2, 3, 4]) == {"FR": 1, "FL": 2, "RR": 3, "RL": 4}
    assert remap_go2_leg_values_to_allgaits({"FR": 1, "FL": 2, "RR": 3, "RL": 4}) == (1, 2, 3, 4)
    with pytest.raises(ValueError):
        remap_allgaits_leg_values_to_go2([1, 2, 3])
    with pytest.raises(ValueError):
        to_go2_leg("RR")
