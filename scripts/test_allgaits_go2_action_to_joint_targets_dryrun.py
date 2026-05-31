#!/usr/bin/env python3
"""Run the offline AllGaits CPG -> IK -> Go2 joint target dry-run."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.gaits import gait_names
from allgaits.isaaclab_port.action_interface import nominal_action
from allgaits.isaaclab_port.action_to_joint_targets import action_to_joint_targets
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model


def _workspace_root() -> Path:
    return Path(
        os.environ.get(
            "CANONICAL_WORKSPACE_ROOT",
            "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions",
        )
    )


def write_markdown(payload: dict[str, object], path: Path) -> None:
    lines = [
        "# P6.2 AllGaits-Go2 Action To Joint Targets Dry-Run",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- gaits_passed: `{payload['gaits_passed']}`",
        f"- gaits_failed: `{payload['gaits_failed']}`",
        f"- normalized_urdf: `{payload['normalized_urdf']}`",
        "- imports_isaac_runtime: `false`",
        "- launches_training: `false`",
        "- sends_joint_commands: `false`",
        "",
        "## Results",
        "",
        "| Gait | Status | Max residual m | Max joint delta rad | Messages |",
        "|---|---|---:|---:|---|",
    ]
    for result in payload["results"]:
        lines.append(
            f"| {result['gait_name']} | `{result['status']}` | {result['max_residual_norm']:.8g} | "
            f"{result['safety']['max_abs_delta_rad']:.8g} | `{result['messages']}` |"
        )
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "This dry-run validates only an offline command path. It is not training, not an Isaac runtime smoke, not locomotion validation, and not real-robot-safe.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    workspace = _workspace_root()
    report_dir = workspace / "reports" / "p6_2"
    report_dir.mkdir(parents=True, exist_ok=True)
    model = load_go2_kinematic_model()
    results: list[dict[str, object]] = []
    failed: list[str] = []
    for gait in gait_names():
        result = action_to_joint_targets(gait, nominal_action(), model=model)
        data = result.to_dict()
        max_residual = max(report["ik"]["residual_norm"] for report in data["leg_reports"])
        data["status"] = "passed" if result.success else "failed"
        data["max_residual_norm"] = max_residual
        results.append(data)
        if not result.success:
            failed.append(gait)
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed" if not failed else "failed",
        "normalized_urdf": str(Path(os.environ.get("NORMALIZED_GO2_URDF", "")) or "env_default"),
        "gaits_total": len(results),
        "gaits_passed": len(results) - len(failed),
        "gaits_failed": len(failed),
        "failed_gaits": failed,
        "action": nominal_action().tolist(),
        "results": results,
        "imports_isaac_runtime": False,
        "launches_training": False,
        "sends_joint_commands": False,
        "real_robot_control": False,
    }
    json_path = report_dir / "action_to_joint_targets_dryrun.json"
    md_path = report_dir / "action_to_joint_targets_dryrun.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_markdown(payload, md_path)
    print(f"dryrun_status={payload['status']}")
    print(f"gaits_passed={payload['gaits_passed']}")
    print(f"gaits_failed={payload['gaits_failed']}")
    print(f"json={json_path}")
    print(f"markdown={md_path}")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
