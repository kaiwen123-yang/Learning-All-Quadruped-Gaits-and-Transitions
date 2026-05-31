#!/usr/bin/env python3
"""Inspect local Isaac Lab / Isaac Sim shutdown-related APIs without launching Isaac Sim."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Match:
    path: str
    line: int
    text: str


PATTERNS = [
    "SimulationApp",
    "AppLauncher",
    "def close",
    ".close(",
    "shutdown",
    "carb",
    "replicator",
    "wait_for_replicator",
    "stop",
]


def _workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT", "/home/kaiwen/allgaits_workspace"))


def _candidate_roots() -> list[Path]:
    roots = [
        _workspace_root() / "external/IsaacLab/source/isaaclab",
        Path(sys.prefix) / "lib/python3.11/site-packages/isaacsim",
        Path(sys.prefix) / "lib/python3.11/site-packages/omni",
    ]
    return [root for root in roots if root.exists()]


def _iter_py_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*.py"):
        rel = str(path)
        if "__pycache__" in rel or "/tests/" in rel:
            continue
        files.append(path)
    return files


def _scan_file(path: Path) -> list[Match]:
    matches: list[Match] = []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return matches
    for index, line in enumerate(lines, start=1):
        lowered = line.lower()
        if any(pattern.lower() in lowered for pattern in PATTERNS):
            matches.append(Match(str(path), index, line.strip()))
    return matches


def inspect() -> dict[str, object]:
    roots = _candidate_roots()
    raw_matches: list[Match] = []
    for root in roots:
        for path in _iter_py_files(root):
            raw_matches.extend(_scan_file(path))

    focused = [
        match
        for match in raw_matches
        if re.search(r"SimulationApp|AppLauncher|def close|wait_for_replicator|replicator|shutdown", match.text, re.I)
    ][:200]

    safe_to_try: list[str] = []
    uncertainty: list[str] = []
    if any("def close" in match.text and "SimulationApp" in match.path for match in focused):
        safe_to_try.append("simulation_app.close()")
    if any("wait_for_replicator" in match.text for match in focused):
        uncertainty.append("wait_for_replicator-related close option appears in source; exact public call signature must be confirmed before use.")
    else:
        uncertainty.append("No clear wait_for_replicator close option found by source scan.")
    if any("shutdown" in match.text.lower() and "carb" in match.text.lower() for match in focused):
        uncertainty.append("carb shutdown references exist, but no safe public replacement for SimulationApp.close was confirmed.")

    possible_methods = sorted(
        {
            "simulation_app.close()" if "close" in match.text.lower() else "source_shutdown_reference"
            for match in focused
        }
    )

    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed",
        "no_isaac_sim_started": True,
        "roots_scanned": [str(root) for root in roots],
        "possible_shutdown_methods": possible_methods,
        "safe_to_try_methods": safe_to_try,
        "uncertainty": uncertainty,
        "source_locations": [asdict(match) for match in focused],
    }


def render_markdown(payload: dict[str, object]) -> str:
    lines = [
        "# Isaac Lab Shutdown API Inspection",
        "",
        f"Generated: {payload['generated']}",
        "",
        f"- Status: `{payload['status']}`",
        f"- No Isaac Sim started: `{payload['no_isaac_sim_started']}`",
        f"- Roots scanned: `{payload['roots_scanned']}`",
        f"- Possible shutdown methods: `{payload['possible_shutdown_methods']}`",
        f"- Safe-to-try methods: `{payload['safe_to_try_methods']}`",
        f"- Uncertainty: `{payload['uncertainty']}`",
        "",
        "## Source Locations",
        "",
    ]
    for item in payload["source_locations"][:80]:
        lines.append(f"- `{item['path']}:{item['line']}`: `{item['text']}`")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    payload = inspect()
    workspace = _workspace_root()
    report_dir = workspace / "reports/shutdown_debug"
    log_dir = workspace / "logs/shutdown_debug"
    report_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "shutdown_api_inspection.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (report_dir / "shutdown_api_inspection.md").write_text(render_markdown(payload), encoding="utf-8")
    (log_dir / "shutdown_api_inspection.log").write_text(
        "\n".join(f"{key}={value}" for key, value in payload.items()) + "\n", encoding="utf-8"
    )
    print(render_markdown(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
