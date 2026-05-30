#!/usr/bin/env python3
"""Run a bounded Go2 normalized-URDF import smoke without training."""

from __future__ import annotations

from datetime import datetime
import importlib.util
import json
import os
from pathlib import Path
import subprocess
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


def _add_isaaclab_source_paths(isaaclab_root: Path) -> list[str]:
    source_root = isaaclab_root / "source"
    added: list[str] = []
    for child in [
        "isaaclab",
        "isaaclab_assets",
        "isaaclab_contrib",
        "isaaclab_mimic",
        "isaaclab_rl",
        "isaaclab_tasks",
    ]:
        candidate = source_root / child
        if candidate.exists() and str(candidate) not in sys.path:
            sys.path.insert(0, str(candidate))
            added.append(str(candidate))
    return added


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


def _run_official_converter(
    isaaclab_root: Path, normalized_urdf: Path, usd_output: Path, timeout_seconds: int
) -> dict[str, object]:
    converter = isaaclab_root / "scripts/tools/convert_urdf.py"
    isaaclab_sh = isaaclab_root / "isaaclab.sh"
    if not converter.exists() or not isaaclab_sh.exists():
        return {
            "official_conversion_attempted_by_script": False,
            "official_conversion_clear": False,
            "official_converter": str(converter),
            "isaaclab_sh": str(isaaclab_sh),
            "returncode": None,
            "failure_type": "go2_urdf_import_api_unclear",
            "reason": "Official Isaac Lab URDF converter or wrapper is missing.",
        }

    usd_output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        str(isaaclab_sh),
        "-p",
        "scripts/tools/convert_urdf.py",
        str(normalized_urdf),
        str(usd_output),
        "--headless",
    ]
    env = os.environ.copy()
    try:
        completed = subprocess.run(
            cmd,
            cwd=isaaclab_root,
            env=env,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=timeout_seconds,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        return {
            "official_conversion_attempted_by_script": True,
            "official_conversion_clear": True,
            "official_converter": str(converter),
            "isaaclab_sh": str(isaaclab_sh),
            "conversion_command": cmd,
            "returncode": None,
            "timed_out": True,
            "timeout_seconds": timeout_seconds,
            "stdout_tail": (exc.stdout or "")[-4000:] if isinstance(exc.stdout, str) else "",
            "failure_type": "go2_urdf_converter_timeout",
            "reason": "Official converter exceeded the bounded smoke timeout.",
        }
    stdout = completed.stdout or ""
    usd_exists = usd_output.exists()
    return {
        "official_conversion_attempted_by_script": True,
        "official_conversion_clear": True,
        "official_converter": str(converter),
        "isaaclab_sh": str(isaaclab_sh),
        "conversion_command": cmd,
        "returncode": completed.returncode,
        "timed_out": False,
        "timeout_seconds": timeout_seconds,
        "stdout_tail": stdout[-4000:],
        "usd_exists_after_conversion": usd_exists,
        "failure_type": None if completed.returncode == 0 and usd_exists else "go2_urdf_converter_failed",
        "reason": "Official converter completed." if completed.returncode == 0 and usd_exists else "Official converter failed or did not create USD.",
    }


def probe_importer_availability() -> dict[str, object]:
    workspace = get_workspace_root()
    isaaclab_root = Path(os.environ.get("ISAACLAB_ROOT", workspace / "external" / "IsaacLab"))
    added_paths = _add_isaaclab_source_paths(isaaclab_root)
    zip_path = workspace / "external/assets/go2_urdf/Go2_URDF.zip"
    urdf_path = workspace / "external/assets/go2_urdf/unpacked/GO2_URDF/urdf/go2_description.urdf"
    normalized_urdf = workspace / "external/assets/go2_urdf/normalized/go2_description_normalized.urdf"
    usd_output = workspace / "results/go2_urdf_import_smoke/go2_description_normalized.usd"
    has_isaaclab = importlib.util.find_spec("isaaclab") is not None
    has_isaacsim = importlib.util.find_spec("isaacsim") is not None
    has_omni = importlib.util.find_spec("omni") is not None
    parse_payload: dict[str, object] = {}
    conversion_payload: dict[str, object] = {
        "official_conversion_attempted_by_script": False,
        "official_conversion_clear": None,
        "official_converter": str(isaaclab_root / "scripts/tools/convert_urdf.py"),
    }
    status = "failed"
    failure_type = "normalized_urdf_missing"
    reason = "Normalized URDF has not been generated yet."
    timeout_seconds = int(os.environ.get("ALLGAITS_GO2_IMPORT_TIMEOUT_SECONDS", "180"))
    if normalized_urdf.exists():
        parse_payload = _parse_normalized_urdf(normalized_urdf)
        input_ok = not parse_payload["missing_expected_movable_joints"] and not parse_payload["missing_meshes"]
        if input_ok:
            conversion_payload = _run_official_converter(isaaclab_root, normalized_urdf, usd_output, timeout_seconds)
            if conversion_payload["failure_type"] is None:
                status = "passed"
                failure_type = None
                reason = "Normalized URDF parsed and official Isaac Lab converter produced USD."
            else:
                failure_type = str(conversion_payload["failure_type"])
                reason = str(conversion_payload["reason"])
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
        "isaaclab_root": str(isaaclab_root),
        "isaaclab_source_paths_added": added_paths,
        "isaaclab_available": has_isaaclab,
        "isaacsim_available": has_isaacsim,
        "omni_available": has_omni,
        "training_started": False,
        "viewer_started": False,
        "real_robot_control_started": False,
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
        "usd_output_path": str(usd_output),
        **parse_payload,
        **conversion_payload,
    }


def render_markdown(payload: dict[str, object]) -> str:
    return "\n".join(
        [
            "# Go2 URDF Import Smoke EULA Retry",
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
            f"- Official conversion attempted: `{payload['official_conversion_attempted_by_script']}`",
            f"- USD output: `{payload['usd_output_path']}`",
            f"- Leg mapping: `{payload['leg_mapping']}`",
            f"- Known Go2 config issue: `{payload['known_go2_config_issue']}`",
            f"- EULA gate: `{payload['eula_gate']}`",
            f"- Path encoding guard: `{payload['path_encoding_guard']}`",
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
    report_dir = workspace_subdir("reports")
    log_dir = workspace_subdir("logs")
    json_text = json.dumps(payload, indent=2, ensure_ascii=False)
    for name in ["go2_urdf_import_smoke_eula_retry_result.json", "go2_urdf_import_smoke_24g_result.json"]:
        (report_dir / name).write_text(json_text + "\n", encoding="utf-8")
    for name in ["go2_urdf_import_smoke_eula_retry_report.md", "go2_urdf_import_smoke_24g_report.md"]:
        (report_dir / name).write_text(render_markdown(payload), encoding="utf-8")
    lines = [f"{key}={value}" for key, value in payload.items()]
    for name in ["go2_urdf_import_smoke_eula_retry.log", "go2_urdf_import_smoke_24g.log"]:
        (log_dir / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
