#!/usr/bin/env python3
"""Check the AllGaits-to-Go2 leg and 12-joint order mapping."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import zipfile

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.gaits import LEGS  # noqa: E402
from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


ZIP_RELATIVE_PATH = Path("external/assets/go2_urdf/Go2_URDF.zip")
URDF_MEMBER = "GO2_URDF/urdf/go2_description.urdf"
LEG_MAPPING = {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}
EXPECTED_ALLGAITS_CONTROL_ORDER = [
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


def movable_joints_from_urdf_text(text: str) -> list[str]:
    root = ET.fromstring(text)
    return [
        joint.attrib["name"]
        for joint in root.findall("joint")
        if joint.attrib.get("type") != "fixed" and "name" in joint.attrib
    ]


def load_movable_joints_from_zip(zip_path: Path) -> list[str]:
    with zipfile.ZipFile(zip_path) as archive:
        return movable_joints_from_urdf_text(archive.read(URDF_MEMBER).decode("utf-8"))


def index_remap(source_order: list[str], observed_order: list[str]) -> list[int]:
    observed_index = {name: idx for idx, name in enumerate(observed_order)}
    return [observed_index[name] for name in source_order]


def build_mapping_report(movable_joints: list[str]) -> dict[str, object]:
    missing = [name for name in EXPECTED_ALLGAITS_CONTROL_ORDER if name not in movable_joints]
    extra = [name for name in movable_joints if name not in EXPECTED_ALLGAITS_CONTROL_ORDER]
    remap = index_remap(EXPECTED_ALLGAITS_CONTROL_ORDER, movable_joints) if not missing else []
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "allgaits_leg_order": list(LEGS),
        "leg_mapping": LEG_MAPPING,
        "go2_urdf_movable_joint_order": movable_joints,
        "recommended_control_joint_order": EXPECTED_ALLGAITS_CONTROL_ORDER,
        "missing_recommended_joints": missing,
        "extra_movable_joints": extra,
        "allgaits_order_to_urdf_observed_index_remap": remap,
        "requires_explicit_reorder": movable_joints != EXPECTED_ALLGAITS_CONTROL_ORDER,
        "config_case_mismatch_risk": "GO2_URDF/config/joint_names_go2_description.yaml contains Fl_thigh_joint in the provided asset audit.",
    }


def render_markdown(report: dict[str, object]) -> str:
    return "\n".join(
        [
            "# Go2 Leg Order Mapping",
            "",
            f"Generated: {report['generated']}",
            "",
            f"- AllGaits leg order: `{report['allgaits_leg_order']}`",
            "- Mapping: `FR->FR, FL->FL, HR->RR, HL->RL`",
            f"- 12 recommended joints complete: `{not report['missing_recommended_joints']}`",
            f"- Requires explicit reorder: `{report['requires_explicit_reorder']}`",
            "",
            "## Recommended Control Order",
            "",
            "```text",
            "\n".join(report["recommended_control_joint_order"]),
            "```",
            "",
            "## Go2 URDF Movable Joint Order",
            "",
            "```text",
            "\n".join(report["go2_urdf_movable_joint_order"]),
            "```",
            "",
            "## Index Remap",
            "",
            "`allgaits_order_to_urdf_observed_index_remap`:",
            "",
            "```text",
            str(report["allgaits_order_to_urdf_observed_index_remap"]),
            "```",
            "",
            "## Risks",
            "",
            "- Do not rely on URDF joint order for action or observation tensors.",
            "- Treat `HR` as Go2 `RR` and `HL` as Go2 `RL`.",
            "- The Go2 config YAML has a casing risk: `Fl_thigh_joint` should be `FL_thigh_joint`.",
            "",
        ]
    )


def main() -> int:
    workspace = get_workspace_root()
    zip_path = workspace / ZIP_RELATIVE_PATH
    json_path = workspace_subdir("reports") / "go2_leg_order_mapping.json"
    md_path = workspace_subdir("reports") / "go2_leg_order_mapping.md"
    try:
        movable = load_movable_joints_from_zip(zip_path)
        report = build_mapping_report(movable)
        report["zip_path"] = str(zip_path)
        report["urdf_member"] = URDF_MEMBER
        json_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
        md_path.write_text(render_markdown(report), encoding="utf-8")
        return 0 if not report["missing_recommended_joints"] else 2
    except Exception as exc:
        payload = {
            "generated": datetime.now().isoformat(timespec="seconds"),
            "status": "failed",
            "failure_type": "go2_leg_mapping_failed",
            "error": repr(exc),
            "zip_path": str(zip_path),
        }
        json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        md_path.write_text(f"# Go2 Leg Order Mapping\n\nFailed: `{exc!r}`\n", encoding="utf-8")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
