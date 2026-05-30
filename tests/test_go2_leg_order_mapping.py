from scripts.check_go2_leg_order_mapping import (
    EXPECTED_ALLGAITS_CONTROL_ORDER,
    LEG_MAPPING,
    build_mapping_report,
    index_remap,
)


def test_leg_mapping_uses_go2_rear_names():
    assert LEG_MAPPING == {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}


def test_expected_control_order_has_12_joints():
    assert EXPECTED_ALLGAITS_CONTROL_ORDER == [
        "FR_hip_joint",
        "FR_thigh_joint",
        "FR_calf_joint",
        "FL_hip_joint",
        "FL_thigh_joint",
        "FL_calf_joint",
        "RR_hip_joint",
        "RR_thigh_joint",
        "RR_calf_joint",
        "RL_hip_joint",
        "RL_thigh_joint",
        "RL_calf_joint",
    ]


def test_index_remap_matches_go2_urdf_order_risk():
    urdf_order = [
        "FL_hip_joint",
        "FL_thigh_joint",
        "FL_calf_joint",
        "FR_hip_joint",
        "FR_thigh_joint",
        "FR_calf_joint",
        "RL_hip_joint",
        "RL_thigh_joint",
        "RL_calf_joint",
        "RR_hip_joint",
        "RR_thigh_joint",
        "RR_calf_joint",
    ]
    assert index_remap(EXPECTED_ALLGAITS_CONTROL_ORDER, urdf_order) == [3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]
    report = build_mapping_report(urdf_order)
    assert report["requires_explicit_reorder"] is True
    assert report["missing_recommended_joints"] == []
