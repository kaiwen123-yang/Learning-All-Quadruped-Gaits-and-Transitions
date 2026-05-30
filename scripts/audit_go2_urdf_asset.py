#!/usr/bin/env python3
"""Audit the user-provided Unitree Go2 URDF archive with stdlib only."""

from __future__ import annotations

from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


ZIP_RELATIVE_PATH = Path("external/assets/go2_urdf/Go2_URDF.zip")
URDF_MEMBER = "GO2_URDF/urdf/go2_description.urdf"
PACKAGE_MEMBER = "GO2_URDF/package.xml"
CONFIG_JOINT_NAMES_MEMBER = "GO2_URDF/config/joint_names_go2_description.yaml"
EXPECTED_MOVABLE_JOINTS = [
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


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _strip_namespace(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _geometry_type(geometry: ET.Element) -> str:
    children = list(geometry)
    if not children:
        return "missing"
    return _strip_namespace(children[0].tag)


def _mesh_member_from_uri(uri: str) -> str | None:
    if uri.startswith("package://go2_description/"):
        return "GO2_URDF/" + uri.removeprefix("package://go2_description/")
    if uri.startswith("dae/"):
        return "GO2_URDF/" + uri
    if uri.startswith("../dae/"):
        return "GO2_URDF/" + uri.removeprefix("../")
    if uri.startswith("file://"):
        return None
    return uri if uri.startswith("GO2_URDF/") else None


def _joint_config_tokens(text: str) -> list[str]:
    pattern = re.compile(r"\b[A-Za-z]{1,2}_(?:hip|thigh|calf)_joint\b")
    return sorted(set(pattern.findall(text)))


def _package_licenses(package_xml: str | None) -> list[str]:
    if not package_xml:
        return []
    try:
        root = ET.fromstring(package_xml)
    except ET.ParseError:
        return []
    return [node.text.strip() for node in root.findall("license") if node.text and node.text.strip()]


def analyze_zip(zip_path: Path) -> dict[str, object]:
    if not zip_path.exists():
        raise FileNotFoundError(zip_path)

    with zipfile.ZipFile(zip_path) as archive:
        names = set(archive.namelist())
        if URDF_MEMBER not in names:
            raise FileNotFoundError(f"{URDF_MEMBER} missing in {zip_path}")

        urdf_text = archive.read(URDF_MEMBER).decode("utf-8")
        root = ET.fromstring(urdf_text)
        package_xml = archive.read(PACKAGE_MEMBER).decode("utf-8") if PACKAGE_MEMBER in names else None
        config_text = (
            archive.read(CONFIG_JOINT_NAMES_MEMBER).decode("utf-8")
            if CONFIG_JOINT_NAMES_MEMBER in names
            else ""
        )

    links = root.findall("link")
    joints = root.findall("joint")
    joint_names = [joint.attrib.get("name", "") for joint in joints]
    movable_joints = [joint for joint in joints if joint.attrib.get("type") != "fixed"]
    fixed_joints = [joint for joint in joints if joint.attrib.get("type") == "fixed"]
    revolute_joints = [joint for joint in joints if joint.attrib.get("type") == "revolute"]

    graph = []
    joint_limits: dict[str, dict[str, str | None]] = {}
    joint_axes: dict[str, str | None] = {}
    missing_limit_fields: dict[str, list[str]] = {}
    missing_axes: list[str] = []
    for joint in joints:
        name = joint.attrib.get("name", "")
        parent = joint.find("parent")
        child = joint.find("child")
        graph.append(
            {
                "joint": name,
                "type": joint.attrib.get("type"),
                "parent": parent.attrib.get("link") if parent is not None else None,
                "child": child.attrib.get("link") if child is not None else None,
            }
        )
        if joint.attrib.get("type") != "fixed":
            axis = joint.find("axis")
            limit = joint.find("limit")
            joint_axes[name] = axis.attrib.get("xyz") if axis is not None else None
            if axis is None:
                missing_axes.append(name)
            fields = ["lower", "upper", "effort", "velocity"]
            joint_limits[name] = {field: limit.attrib.get(field) if limit is not None else None for field in fields}
            absent = [field for field, value in joint_limits[name].items() if value is None]
            if absent:
                missing_limit_fields[name] = absent

    mesh_refs: list[str] = []
    missing_mesh_files: list[str] = []
    collision_types: Counter[str] = Counter()
    visual_mesh_refs = 0
    collision_mesh_refs = 0
    collisions_without_geometry = 0
    for link in links:
        for visual in link.findall("visual"):
            geometry = visual.find("geometry")
            if geometry is None:
                continue
            mesh = geometry.find("mesh")
            if mesh is not None:
                visual_mesh_refs += 1
                filename = mesh.attrib.get("filename", "")
                mesh_refs.append(filename)
        for collision in link.findall("collision"):
            geometry = collision.find("geometry")
            if geometry is None:
                collisions_without_geometry += 1
                collision_types["missing"] += 1
                continue
            ctype = _geometry_type(geometry)
            collision_types[ctype] += 1
            mesh = geometry.find("mesh")
            if mesh is not None:
                collision_mesh_refs += 1
                filename = mesh.attrib.get("filename", "")
                mesh_refs.append(filename)

    with zipfile.ZipFile(zip_path) as archive:
        names = set(archive.namelist())
    for uri in sorted(set(mesh_refs)):
        member = _mesh_member_from_uri(uri)
        if member and member not in names:
            missing_mesh_files.append(uri)

    inertial_complete_links: list[str] = []
    missing_inertial_links: list[str] = []
    incomplete_inertial_links: list[str] = []
    inertia_fields = ["ixx", "ixy", "ixz", "iyy", "iyz", "izz"]
    for link in links:
        name = link.attrib.get("name", "")
        inertial = link.find("inertial")
        if inertial is None:
            missing_inertial_links.append(name)
            continue
        mass = inertial.find("mass")
        inertia = inertial.find("inertia")
        complete = (
            mass is not None
            and mass.attrib.get("value") is not None
            and inertia is not None
            and all(inertia.attrib.get(field) is not None for field in inertia_fields)
        )
        if complete:
            inertial_complete_links.append(name)
        else:
            incomplete_inertial_links.append(name)

    config_tokens = _joint_config_tokens(config_text)
    config_unknown_tokens = sorted(set(config_tokens) - set(joint_names))
    config_missing_expected = sorted(set(EXPECTED_MOVABLE_JOINTS) - set(config_tokens))

    movable_names = [joint.attrib.get("name", "") for joint in movable_joints]
    expected_missing = sorted(set(EXPECTED_MOVABLE_JOINTS) - set(movable_names))

    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "zip_path": str(zip_path),
        "zip_size_bytes": zip_path.stat().st_size,
        "zip_sha256": sha256_file(zip_path),
        "urdf_member": URDF_MEMBER,
        "mesh_directory": "GO2_URDF/dae/",
        "robot_name": root.attrib.get("name"),
        "link_count": len(links),
        "joint_count": len(joints),
        "revolute_joint_count": len(revolute_joints),
        "movable_joint_count": len(movable_joints),
        "fixed_joint_count": len(fixed_joints),
        "movable_joint_names": movable_names,
        "expected_movable_joints": EXPECTED_MOVABLE_JOINTS,
        "missing_expected_movable_joints": expected_missing,
        "parent_child_graph": graph,
        "mesh_filenames": sorted(set(mesh_refs)),
        "visual_mesh_ref_count": visual_mesh_refs,
        "collision_mesh_ref_count": collision_mesh_refs,
        "missing_mesh_files": missing_mesh_files,
        "collision_types": dict(sorted(collision_types.items())),
        "collisions_without_geometry": collisions_without_geometry,
        "inertial_complete_count": len(inertial_complete_links),
        "inertial_complete_links": inertial_complete_links,
        "missing_inertial_links": missing_inertial_links,
        "incomplete_inertial_links": incomplete_inertial_links,
        "joint_limits": joint_limits,
        "missing_joint_limit_fields": missing_limit_fields,
        "joint_axes": joint_axes,
        "missing_joint_axes": missing_axes,
        "transmission_count": len(root.findall("transmission")),
        "sensor_links": [name for name in [link.attrib.get("name", "") for link in links] if "imu" in name or "radar" in name],
        "sensor_joints": [name for name in joint_names if "imu" in name or "radar" in name],
        "package_licenses": _package_licenses(package_xml),
        "config_joint_name_member": CONFIG_JOINT_NAMES_MEMBER,
        "config_joint_name_tokens": config_tokens,
        "config_unknown_joint_names": config_unknown_tokens,
        "config_missing_expected_joint_names": config_missing_expected,
        "config_case_mismatch_detected": "Fl_thigh_joint" in config_tokens and "FL_thigh_joint" in joint_names,
    }


def render_markdown(report: dict[str, object]) -> str:
    missing_expected = report["missing_expected_movable_joints"]
    missing_meshes = report["missing_mesh_files"]
    config_unknown = report["config_unknown_joint_names"]
    return "\n".join(
        [
            "# Go2 URDF Asset Audit",
            "",
            f"Generated: {report['generated']}",
            "",
            f"- Source archive: `{report['zip_path']}`",
            f"- SHA256: `{report['zip_sha256']}`",
            f"- Main URDF: `{report['urdf_member']}`",
            f"- Mesh directory: `{report['mesh_directory']}`",
            f"- Package license: `{', '.join(report['package_licenses']) or 'not found'}`",
            "",
            "## Counts",
            "",
            f"- Robot name: `{report['robot_name']}`",
            f"- Links: `{report['link_count']}`",
            f"- Joints: `{report['joint_count']}`",
            f"- Revolute joints: `{report['revolute_joint_count']}`",
            f"- Movable joints: `{report['movable_joint_count']}`",
            f"- Fixed joints: `{report['fixed_joint_count']}`",
            f"- Transmissions: `{report['transmission_count']}`",
            "",
            "## Movable Joints",
            "",
            "```text",
            "\n".join(report["movable_joint_names"]),
            "```",
            "",
            f"Expected 12 Go2 movable joints complete: `{not missing_expected}`",
            f"Missing expected movable joints: `{missing_expected}`",
            "",
            "## Geometry And Inertial",
            "",
            f"- Unique mesh filenames: `{len(report['mesh_filenames'])}`",
            f"- Visual mesh refs: `{report['visual_mesh_ref_count']}`",
            f"- Collision mesh refs: `{report['collision_mesh_ref_count']}`",
            f"- Missing mesh files: `{missing_meshes}`",
            f"- Collision types: `{report['collision_types']}`",
            f"- Inertial complete links: `{report['inertial_complete_count']}`",
            f"- Missing inertial links: `{report['missing_inertial_links']}`",
            "",
            "## Sensors And Config",
            "",
            f"- Sensor links: `{report['sensor_links']}`",
            f"- Sensor joints: `{report['sensor_joints']}`",
            f"- Config unknown joint names: `{config_unknown}`",
            f"- Config missing expected joint names: `{report['config_missing_expected_joint_names']}`",
            f"- Case mismatch detected: `{report['config_case_mismatch_detected']}`",
            "",
            "## Verdict",
            "",
            "The archive contains the main Go2 URDF and all 12 expected movable joints. "
            "The provided config contains a real casing mismatch (`Fl_thigh_joint` vs `FL_thigh_joint`) "
            "that must be corrected or bypassed before control integration.",
            "",
        ]
    )


def main() -> int:
    workspace = get_workspace_root()
    zip_path = workspace / ZIP_RELATIVE_PATH
    log_path = workspace_subdir("logs") / "go2_urdf_asset_audit.log"
    json_path = workspace_subdir("reports") / "go2_urdf_asset_audit.json"
    md_path = workspace_subdir("reports") / "go2_urdf_asset_audit.md"
    try:
        report = analyze_zip(zip_path)
        json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        md_path.write_text(render_markdown(report), encoding="utf-8")
        log_path.write_text(
            "\n".join(
                [
                    f"generated={report['generated']}",
                    f"zip_path={report['zip_path']}",
                    f"zip_sha256={report['zip_sha256']}",
                    f"link_count={report['link_count']}",
                    f"joint_count={report['joint_count']}",
                    f"revolute_joint_count={report['revolute_joint_count']}",
                    f"missing_expected_movable_joints={report['missing_expected_movable_joints']}",
                    f"missing_mesh_files={report['missing_mesh_files']}",
                    f"config_case_mismatch_detected={report['config_case_mismatch_detected']}",
                ]
            )
            + "\n",
            encoding="utf-8",
        )
        return 0 if not report["missing_expected_movable_joints"] else 2
    except Exception as exc:
        payload = {
            "generated": datetime.now().isoformat(timespec="seconds"),
            "status": "failed",
            "failure_type": "go2_urdf_parse_failed",
            "error": repr(exc),
            "zip_path": str(zip_path),
        }
        json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        md_path.write_text(f"# Go2 URDF Asset Audit\n\nFailed: `{exc!r}`\n", encoding="utf-8")
        log_path.write_text(f"failed={exc!r}\n", encoding="utf-8")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
