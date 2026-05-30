#!/usr/bin/env python3
"""Create a normalized generated Go2 URDF copy for Isaac Lab import smoke."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import shutil
import sys
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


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
LEG_MAPPING = {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}
OFFICIAL_RECOMMENDED_RAM_GIB = 32.0


def _memory_visible_gib() -> float | None:
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                return round(int(line.split()[1]) / 1024 / 1024, 2)
    except Exception:
        return None
    return None


def _swap_visible_gib() -> float | None:
    total_kb = 0
    try:
        for line in Path("/proc/swaps").read_text(encoding="utf-8").splitlines()[1:]:
            parts = line.split()
            if len(parts) >= 3:
                total_kb += int(parts[2])
    except Exception:
        return None
    return round(total_kb / 1024 / 1024, 2)


def _path_encoding_guard() -> dict[str, object]:
    workspace = get_workspace_root()
    resolved = workspace.resolve() if workspace.exists() else workspace
    return {
        "workspace_root": str(workspace),
        "workspace_root_is_ascii": all(ord(ch) < 128 for ch in str(workspace)),
        "workspace_root_exists": workspace.exists(),
        "workspace_root_is_symlink": workspace.is_symlink(),
        "workspace_root_resolved": str(resolved),
        "canonical_workspace_root": os.environ.get("CANONICAL_WORKSPACE_ROOT") or str(resolved),
        "uses_ascii_symlink": workspace.is_symlink() and all(ord(ch) < 128 for ch in str(workspace)),
    }


def _eula_gate() -> dict[str, object]:
    value = os.environ.get("OMNI_KIT_ACCEPT_EULA")
    return {
        "user_explicit_eula_acceptance": True,
        "eula_env_var": "OMNI_KIT_ACCEPT_EULA",
        "eula_env_present": value is not None,
        "eula_env_value": value,
        "eula_env_value_accepted": value is not None and value.lower() in {"y", "yes", "1"},
        "persisted_to_shell_profile": False,
    }


def _mesh_refs(root: ET.Element) -> list[str]:
    refs: list[str] = []
    for mesh in root.findall(".//mesh"):
        filename = mesh.attrib.get("filename")
        if filename:
            refs.append(filename)
    return refs


def _rewrite_mesh_paths(root: ET.Element) -> list[dict[str, str]]:
    rewrites: list[dict[str, str]] = []
    prefix = "package://go2_description/dae/"
    for mesh in root.findall(".//mesh"):
        filename = mesh.attrib.get("filename", "")
        if filename.startswith(prefix):
            new_filename = f"dae/{filename.removeprefix(prefix)}"
            mesh.set("filename", new_filename)
            rewrites.append({"from": filename, "to": new_filename})
    return rewrites


def normalize_go2_urdf() -> dict[str, object]:
    workspace = get_workspace_root()
    source_root = workspace / "external/assets/go2_urdf/unpacked/GO2_URDF"
    source_urdf = source_root / "urdf/go2_description.urdf"
    source_dae = source_root / "dae"
    normalized_root = workspace / "external/assets/go2_urdf/normalized"
    normalized_dae = normalized_root / "dae"
    normalized_urdf = normalized_root / "go2_description_normalized.urdf"

    if not source_urdf.exists():
        raise FileNotFoundError(source_urdf)
    if not source_dae.exists():
        raise FileNotFoundError(source_dae)

    normalized_root.mkdir(parents=True, exist_ok=True)
    normalized_dae.mkdir(parents=True, exist_ok=True)

    tree = ET.parse(source_urdf)
    root = tree.getroot()
    movable_joints = [
        joint.attrib["name"]
        for joint in root.findall("joint")
        if joint.attrib.get("type") != "fixed" and "name" in joint.attrib
    ]
    missing_joints = sorted(set(EXPECTED_MOVABLE_JOINTS) - set(movable_joints))
    rewrites = _rewrite_mesh_paths(root)
    rewritten_refs = sorted(set(_mesh_refs(root)))

    copied_meshes: list[str] = []
    missing_meshes: list[str] = []
    for ref in rewritten_refs:
        if not ref.startswith("dae/"):
            continue
        mesh_name = Path(ref).name
        src = source_dae / mesh_name
        dst = normalized_dae / mesh_name
        if src.exists():
            shutil.copy2(src, dst)
            copied_meshes.append(mesh_name)
        else:
            missing_meshes.append(mesh_name)

    tree.write(normalized_urdf, encoding="utf-8", xml_declaration=True)
    memory_visible_gib = _memory_visible_gib()
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed" if not missing_joints and not missing_meshes else "failed",
        "failure_type": None if not missing_joints and not missing_meshes else "go2_urdf_normalization_failed",
        "source_urdf": str(source_urdf),
        "normalized_urdf": str(normalized_urdf),
        "original_urdf_modified": False,
        "mesh_rewrites": rewrites,
        "copied_meshes": sorted(copied_meshes),
        "missing_meshes": sorted(missing_meshes),
        "movable_joint_count": len(movable_joints),
        "movable_joint_names": movable_joints,
        "missing_expected_movable_joints": missing_joints,
        "leg_mapping": LEG_MAPPING,
        "known_go2_config_issue": "Fl_thigh_joint should be FL_thigh_joint",
        "eula_gate": _eula_gate(),
        "path_encoding_guard": _path_encoding_guard(),
        "memory_visible_gib": memory_visible_gib,
        "swap_visible_gib": _swap_visible_gib(),
        "memory_below_official_recommended": (
            memory_visible_gib is None or memory_visible_gib < OFFICIAL_RECOMMENDED_RAM_GIB
        ),
        "memory_user_accepted_24g_plus_swap": True,
        "training_allowed": False,
        "viewer_allowed": False,
        "real_robot_control_allowed": False,
    }


def render_markdown(payload: dict[str, object]) -> str:
    return "\n".join(
        [
            "# Go2 URDF Normalization EULA Retry Report",
            "",
            f"Generated: {payload['generated']}",
            "",
            f"- Status: `{payload['status']}`",
            f"- Failure type: `{payload['failure_type']}`",
            f"- Source URDF: `{payload['source_urdf']}`",
            f"- Normalized URDF: `{payload['normalized_urdf']}`",
            f"- Original URDF modified: `{payload['original_urdf_modified']}`",
            f"- Movable joints: `{payload['movable_joint_count']}`",
            f"- Missing expected movable joints: `{payload['missing_expected_movable_joints']}`",
            f"- Missing meshes: `{payload['missing_meshes']}`",
            f"- Leg mapping: `{payload['leg_mapping']}`",
            f"- Known Go2 config issue: `{payload['known_go2_config_issue']}`",
            f"- EULA gate: `{payload['eula_gate']}`",
            f"- Path encoding guard: `{payload['path_encoding_guard']}`",
            f"- memory_visible_gib: `{payload['memory_visible_gib']}`",
            f"- swap_visible_gib: `{payload['swap_visible_gib']}`",
            f"- memory_below_official_recommended: `{payload['memory_below_official_recommended']}`",
            f"- training_allowed: `{payload['training_allowed']}`",
            "",
            "The normalized file is generated under WORKSPACE_ROOT external assets and must not be committed.",
            "",
        ]
    )


def main() -> int:
    try:
        payload = normalize_go2_urdf()
    except Exception as exc:
        memory_visible_gib = _memory_visible_gib()
        payload = {
            "generated": datetime.now().isoformat(timespec="seconds"),
            "status": "failed",
            "failure_type": "go2_urdf_normalization_failed",
            "error": repr(exc),
            "eula_gate": _eula_gate(),
            "path_encoding_guard": _path_encoding_guard(),
            "memory_visible_gib": memory_visible_gib,
            "swap_visible_gib": _swap_visible_gib(),
            "memory_below_official_recommended": (
                memory_visible_gib is None or memory_visible_gib < OFFICIAL_RECOMMENDED_RAM_GIB
            ),
            "memory_user_accepted_24g_plus_swap": True,
            "training_allowed": False,
            "viewer_allowed": False,
            "real_robot_control_allowed": False,
        }
    report_dir = workspace_subdir("reports")
    log_dir = workspace_subdir("logs")
    json_text = json.dumps(payload, indent=2, ensure_ascii=False)
    for name in ["go2_urdf_normalization_eula_retry.json", "go2_urdf_normalization_24g.json"]:
        (report_dir / name).write_text(json_text + "\n", encoding="utf-8")
    for name in ["go2_urdf_normalization_eula_retry_report.md", "go2_urdf_normalization_24g_report.md"]:
        (report_dir / name).write_text(render_markdown(payload), encoding="utf-8")
    lines = [f"{key}={value}" for key, value in payload.items()]
    for name in ["go2_urdf_normalization_eula_retry.log", "go2_urdf_normalization_24g.log"]:
        (log_dir / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
