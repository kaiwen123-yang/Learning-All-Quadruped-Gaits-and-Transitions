#!/usr/bin/env python3
"""Preflight Go2 URDF import smoke inputs without launching training."""

from __future__ import annotations

from datetime import datetime
import importlib.util
import json
from pathlib import Path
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


def _parse_normalized_urdf(path: Path) -> dict[str, object]:
    root = ET.parse(path).getroot()
    movable_joints = [
        joint.attrib["name"]
        for joint in root.findall("joint")
        if joint.attrib.get("type") != "fixed" and "name" in joint.attrib
    ]
    mesh_refs = sorted(
        {mesh.attrib.get("filename", "") for mesh in root.findall(".//mesh") if mesh.attrib.get("filename")}
    )
    missing_meshes = []
    for ref in mesh_refs:
        if ref.startswith("dae/") and not (path.parent / ref).exists():
            missing_meshes.append(ref)
    return {
        "movable_joint_count": len(movable_joints),
        "movable_joint_names": movable_joints,
        "missing_expected_movable_joints": sorted(set(EXPECTED_MOVABLE_JOINTS) - set(movable_joints)),
        "mesh_refs": mesh_refs,
        "missing_meshes": missing_meshes,
    }


def probe_importer_availability() -> dict[str, object]:
    workspace = get_workspace_root()
    zip_path = workspace / "external/assets/go2_urdf/Go2_URDF.zip"
    urdf_path = workspace / "external/assets/go2_urdf/unpacked/GO2_URDF/urdf/go2_description.urdf"
    normalized_urdf = workspace / "external/assets/go2_urdf/normalized/go2_description_normalized.urdf"
    has_isaaclab = importlib.util.find_spec("isaaclab") is not None
    has_isaacsim = importlib.util.find_spec("isaacsim") is not None
    has_omni = importlib.util.find_spec("omni") is not None
    parse_payload: dict[str, object] = {}
    status = "failed"
    failure_type = "normalized_urdf_missing"
    reason = "Normalized URDF has not been generated yet."
    if normalized_urdf.exists():
        parse_payload = _parse_normalized_urdf(normalized_urdf)
        input_ok = not parse_payload["missing_expected_movable_joints"] and not parse_payload["missing_meshes"]
        if input_ok and has_isaaclab and has_isaacsim and has_omni:
            status = "passed"
            failure_type = None
            reason = "Normalized URDF and Isaac import modules are available; official conversion command may run."
        elif input_ok:
            status = "skipped"
            failure_type = "isaaclab_import_unavailable"
            reason = "Normalized URDF is valid, but Isaac Lab/Isaac Sim are unavailable in this Python environment."
        else:
            failure_type = "go2_urdf_import_preflight_failed"
            reason = "Normalized URDF is missing expected movable joints or mesh files."
    memory_visible_gib = _memory_visible_gib()
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "failure_type": failure_type,
        "reason": reason,
        "zip_path": str(zip_path),
        "zip_exists": zip_path.exists(),
        "urdf_path": str(urdf_path),
        "urdf_exists": urdf_path.exists(),
        "normalized_urdf_path": str(normalized_urdf),
        "normalized_urdf_exists": normalized_urdf.exists(),
        "isaaclab_available": has_isaaclab,
        "isaacsim_available": has_isaacsim,
        "omni_available": has_omni,
        "official_converter": str(workspace / "external/IsaacLab/scripts/tools/convert_urdf.py"),
        "official_conversion_attempted_by_script": False,
        "training_started": False,
        "real_robot_control_started": False,
        "leg_mapping": LEG_MAPPING,
        "known_go2_config_issue": "Fl_thigh_joint should be FL_thigh_joint",
        "memory_visible_gib": memory_visible_gib,
        "swap_visible_gib": _swap_visible_gib(),
        "memory_below_official_recommended": (
            memory_visible_gib is None or memory_visible_gib < OFFICIAL_RECOMMENDED_RAM_GIB
        ),
        "memory_user_accepted_24g_plus_swap": True,
        "training_allowed": False,
        "usd_output_path": None,
        **parse_payload,
    }


def render_markdown(payload: dict[str, object]) -> str:
    return "\n".join(
        [
            "# Go2 URDF Import Smoke",
            "",
            f"Generated: {payload['generated']}",
            "",
            f"- Status: `{payload['status']}`",
            f"- Failure type: `{payload['failure_type']}`",
            f"- Reason: {payload['reason']}",
            f"- Source zip: `{payload['zip_path']}`",
            f"- Main URDF exists: `{payload['urdf_exists']}`",
            f"- Normalized URDF exists: `{payload['normalized_urdf_exists']}`",
            f"- Movable joint count: `{payload.get('movable_joint_count')}`",
            f"- Missing meshes: `{payload.get('missing_meshes')}`",
            f"- Leg mapping: `{payload['leg_mapping']}`",
            f"- Known Go2 config issue: `{payload['known_go2_config_issue']}`",
            f"- memory_visible_gib: `{payload['memory_visible_gib']}`",
            f"- swap_visible_gib: `{payload['swap_visible_gib']}`",
            f"- training_allowed: `{payload['training_allowed']}`",
            "",
            "No training, viewer launch, RL rollout, or real robot control was started.",
            "",
        ]
    )


def main() -> int:
    payload = probe_importer_availability()
    json_path = workspace_subdir("reports") / "go2_urdf_import_smoke_24g_result.json"
    md_path = workspace_subdir("reports") / "go2_urdf_import_smoke_24g_report.md"
    log_path = workspace_subdir("logs") / "go2_urdf_import_smoke_24g.log"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(render_markdown(payload), encoding="utf-8")
    lines = [f"{key}={value}" for key, value in payload.items()]
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    return 0 if payload["status"] in {"passed", "skipped"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
