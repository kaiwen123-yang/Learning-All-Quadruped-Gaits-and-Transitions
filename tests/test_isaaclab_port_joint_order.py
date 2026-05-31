import json

import pytest

from allgaits.isaaclab_port.joint_order import (
    ALLGAITS_INTERNAL_JOINT_ORDER,
    CONTROL_TO_NORMALIZED_URDF_INDICES,
    GO2_CONTROL_JOINT_ORDER,
    GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER,
    index_remap,
    internal_to_urdf_joint_names,
    reorder_values,
    validate_current_go2_audit_report,
    validate_go2_joint_order,
)


def test_internal_to_go2_joint_order_maps_rear_legs():
    assert ALLGAITS_INTERNAL_JOINT_ORDER == (
        "FR_hip",
        "FR_thigh",
        "FR_calf",
        "FL_hip",
        "FL_thigh",
        "FL_calf",
        "HR_hip",
        "HR_thigh",
        "HR_calf",
        "HL_hip",
        "HL_thigh",
        "HL_calf",
    )
    assert internal_to_urdf_joint_names() == GO2_CONTROL_JOINT_ORDER


def test_normalized_urdf_order_requires_explicit_reorder():
    assert GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER[:3] == (
        "FL_hip_joint",
        "FL_thigh_joint",
        "FL_calf_joint",
    )
    assert index_remap(GO2_CONTROL_JOINT_ORDER, GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER) == (
        3,
        4,
        5,
        0,
        1,
        2,
        9,
        10,
        11,
        6,
        7,
        8,
    )
    assert CONTROL_TO_NORMALIZED_URDF_INDICES == (3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8)


def test_joint_order_validation_and_reorder():
    validate_go2_joint_order(GO2_CONTROL_JOINT_ORDER)
    assert reorder_values(tuple(range(12)), CONTROL_TO_NORMALIZED_URDF_INDICES) == (
        3,
        4,
        5,
        0,
        1,
        2,
        9,
        10,
        11,
        6,
        7,
        8,
    )
    with pytest.raises(ValueError):
        validate_go2_joint_order(("Fl_thigh_joint",))


def test_current_go2_audit_report_validation(tmp_path):
    report = tmp_path / "go2_urdf_asset_audit.json"
    report.write_text(json.dumps({"movable_joint_names": list(GO2_NORMALIZED_URDF_MOVABLE_JOINT_ORDER)}), encoding="utf-8")
    validate_current_go2_audit_report(report)
    bad_report = tmp_path / "bad.json"
    bad_report.write_text(json.dumps({"movable_joint_names": ["Fl_thigh_joint"]}), encoding="utf-8")
    with pytest.raises(ValueError):
        validate_current_go2_audit_report(bad_report)
