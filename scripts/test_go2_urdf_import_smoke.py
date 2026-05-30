#!/usr/bin/env python3
"""Smoke-test hook for future Isaac Lab Go2 URDF import conversion."""

from __future__ import annotations

from datetime import datetime
import importlib.util
import json
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


def probe_importer_availability() -> dict[str, object]:
    workspace = get_workspace_root()
    zip_path = workspace / "external/assets/go2_urdf/Go2_URDF.zip"
    urdf_path = workspace / "external/assets/go2_urdf/unpacked/GO2_URDF/urdf/go2_description.urdf"
    has_isaaclab = importlib.util.find_spec("isaaclab") is not None
    has_isaacsim = importlib.util.find_spec("isaacsim") is not None
    has_omni = importlib.util.find_spec("omni") is not None
    status = "skipped"
    failure_type = "isaaclab_import_failed"
    if has_isaaclab and has_isaacsim and has_omni:
        status = "blocked"
        failure_type = "urdf_importer_failed"
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": status,
        "failure_type": failure_type,
        "reason": (
            "Isaac Lab/Isaac Sim are not installed in the current Python environment."
            if status == "skipped"
            else "Importer API must be selected from official Isaac Lab/Isaac Sim docs before conversion code is added."
        ),
        "zip_path": str(zip_path),
        "zip_exists": zip_path.exists(),
        "urdf_path": str(urdf_path),
        "urdf_exists": urdf_path.exists(),
        "isaaclab_available": has_isaaclab,
        "isaacsim_available": has_isaacsim,
        "omni_available": has_omni,
        "training_started": False,
        "real_robot_control_started": False,
        "usd_output_path": None,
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
            "",
            "No training, viewer launch, RL rollout, or real robot control was started.",
            "",
        ]
    )


def main() -> int:
    payload = probe_importer_availability()
    json_path = workspace_subdir("reports") / "go2_urdf_import_smoke_result.json"
    md_path = workspace_subdir("reports") / "go2_urdf_import_smoke_report.md"
    log_path = workspace_subdir("logs") / "go2_urdf_import_smoke.log"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    md_path.write_text(render_markdown(payload), encoding="utf-8")
    log_path.write_text("\n".join(f"{key}={value}" for key, value in payload.items()) + "\n", encoding="utf-8")
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
