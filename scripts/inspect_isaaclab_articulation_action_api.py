#!/usr/bin/env python3
"""Inspect local Isaac Lab source for articulation joint target APIs."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import re


PATTERNS = {
    "set_joint_position_target": r"def\s+set_joint_position_target\s*\(",
    "set_joint_velocity_target": r"def\s+set_joint_velocity_target\s*\(",
    "set_joint_effort_target": r"def\s+set_joint_effort_target\s*\(",
    "write_data_to_sim": r"def\s+write_data_to_sim\s*\(",
    "update": r"def\s+update\s*\(",
    "find_joints": r"def\s+find_joints\s*\(",
    "joint_names": r"joint_names",
    "DCMotorCfg": r"class\s+DCMotorCfg|DCMotorCfg",
    "IdealPDActuator": r"class\s+IdealPDActuator|IdealPDActuator",
}


def _workspace_root() -> Path:
    return Path(
        os.environ.get(
            "CANONICAL_WORKSPACE_ROOT",
            "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions",
        )
    )


def _line_for_pattern(path: Path, pattern: str) -> int | None:
    regex = re.compile(pattern)
    try:
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), start=1):
            if regex.search(line):
                return lineno
    except OSError:
        return None
    return None


def inspect_source(isaaclab_root: Path) -> dict[str, object]:
    candidates = [
        isaaclab_root / "source/isaaclab/isaaclab/assets/articulation/articulation.py",
        isaaclab_root / "source/isaaclab/isaaclab/actuators/actuator_pd.py",
        isaaclab_root / "source/isaaclab_assets/isaaclab_assets/robots/unitree.py",
        isaaclab_root / "source/isaaclab_tasks/isaaclab_tasks/direct/anymal_c/anymal_c_env.py",
        isaaclab_root / "source/isaaclab/test/assets/test_articulation.py",
    ]
    source_locations: dict[str, list[dict[str, object]]] = {key: [] for key in PATTERNS}
    for path in candidates:
        if not path.exists():
            continue
        for name, pattern in PATTERNS.items():
            lineno = _line_for_pattern(path, pattern)
            if lineno is not None:
                source_locations[name].append({"path": str(path), "line": lineno})
    required = [
        "set_joint_position_target",
        "write_data_to_sim",
        "update",
        "find_joints",
        "joint_names",
        "DCMotorCfg",
    ]
    missing_required = [name for name in required if not source_locations[name]]
    return {
        "api_found": not missing_required,
        "missing_required": missing_required,
        "methods": {name: bool(locations) for name, locations in source_locations.items()},
        "source_locations": source_locations,
        "recommended_safe_smoke_method": (
            "Articulation.set_joint_position_target(q_target, joint_ids=joint_ids), "
            "Articulation.write_data_to_sim(), sim.step(render=False), Articulation.update(dt)"
        ),
        "uncertainty": [
            "Actual runtime joint order must still be validated from robot.joint_names/find_joints.",
            "The Go2 USD has passed asset spawn/reset/step, but ArticulationCfg wrapping must still be runtime-checked before any command smoke is trusted.",
            "Position targets are handled by configured actuators and do not prove a validated torque-level controller.",
        ],
    }


def write_markdown(payload: dict[str, object], path: Path) -> None:
    lines = [
        "# P6.2 Isaac Lab Articulation Joint Target API Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- api_found: `{payload['api_found']}`",
        f"- isaac_joint_target_api_unclear: `{payload['isaac_joint_target_api_unclear']}`",
        f"- isaaclab_root: `{payload['isaaclab_root']}`",
        "",
        "## Methods",
        "",
    ]
    for name, found in payload["methods"].items():
        lines.append(f"- `{name}`: `{found}`")
    lines.extend(["", "## Source Locations", ""])
    for name, locations in payload["source_locations"].items():
        if not locations:
            lines.append(f"- `{name}`: not found")
            continue
        for location in locations:
            lines.append(f"- `{name}`: `{location['path']}:{location['line']}`")
    lines.extend(["", "## Recommended Safe Smoke Method", "", f"`{payload['recommended_safe_smoke_method']}`", ""])
    lines.extend(["## Uncertainty", ""])
    for item in payload["uncertainty"]:
        lines.append(f"- {item}")
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "- This source audit does not launch Isaac, train, run a viewer, or send commands.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    workspace = _workspace_root()
    report_dir = workspace / "reports" / "p6_2"
    report_dir.mkdir(parents=True, exist_ok=True)
    isaaclab_root = Path(os.environ.get("ISAACLAB_ROOT", "/home/kaiwen/allgaits_workspace/external/IsaacLab"))
    result = inspect_source(isaaclab_root)
    payload = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "isaaclab_root": str(isaaclab_root),
        "isaac_joint_target_api_unclear": not result["api_found"],
        "imports_isaac_runtime": False,
        "launches_simulation": False,
        "launches_training": False,
        **result,
    }
    json_path = report_dir / "isaaclab_articulation_action_api.json"
    md_path = report_dir / "isaaclab_articulation_action_api.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    write_markdown(payload, md_path)
    print(f"api_found={payload['api_found']}")
    print(f"isaac_joint_target_api_unclear={payload['isaac_joint_target_api_unclear']}")
    print(f"json={json_path}")
    print(f"markdown={md_path}")
    return 0 if payload["api_found"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
