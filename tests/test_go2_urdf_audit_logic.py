from pathlib import Path
import zipfile

from scripts.audit_go2_urdf_asset import URDF_MEMBER, analyze_zip


def test_go2_urdf_audit_logic_handles_minimal_archive(tmp_path: Path):
    archive_path = tmp_path / "Go2_URDF.zip"
    urdf = """<?xml version="1.0"?>
<robot name="go2_description">
  <link name="base"><inertial><mass value="1"/><inertia ixx="1" ixy="0" ixz="0" iyy="1" iyz="0" izz="1"/></inertial></link>
  <link name="FR_hip"/>
  <joint name="FR_hip_joint" type="revolute">
    <parent link="base"/><child link="FR_hip"/>
    <axis xyz="1 0 0"/><limit lower="-1" upper="1" effort="1" velocity="1"/>
  </joint>
</robot>
"""
    with zipfile.ZipFile(archive_path, "w") as archive:
        archive.writestr(URDF_MEMBER, urdf)
        archive.writestr("GO2_URDF/package.xml", "<package><license>BSD</license></package>")
        archive.writestr("GO2_URDF/config/joint_names_go2_description.yaml", "FR_hip_joint\n")

    report = analyze_zip(archive_path)

    assert report["robot_name"] == "go2_description"
    assert report["link_count"] == 2
    assert report["joint_count"] == 1
    assert report["revolute_joint_count"] == 1
    assert report["missing_mesh_files"] == []
    assert "BSD" in report["package_licenses"]


def test_go2_urdf_audit_detects_config_case_mismatch(tmp_path: Path):
    archive_path = tmp_path / "Go2_URDF.zip"
    urdf = """<robot name="go2_description">
  <link name="base"/>
  <link name="FL_thigh"/>
  <joint name="FL_thigh_joint" type="revolute">
    <parent link="base"/><child link="FL_thigh"/>
    <axis xyz="0 1 0"/><limit lower="-1" upper="1" effort="1" velocity="1"/>
  </joint>
</robot>
"""
    with zipfile.ZipFile(archive_path, "w") as archive:
        archive.writestr(URDF_MEMBER, urdf)
        archive.writestr("GO2_URDF/config/joint_names_go2_description.yaml", "Fl_thigh_joint\n")

    report = analyze_zip(archive_path)

    assert report["config_case_mismatch_detected"] is True
    assert report["config_unknown_joint_names"] == ["Fl_thigh_joint"]
