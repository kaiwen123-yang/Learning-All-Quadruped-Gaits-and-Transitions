#!/usr/bin/env python3
"""Audit local Isaac Lab task/trainer package state without launching Isaac Sim."""

from __future__ import annotations

from datetime import datetime
import importlib.metadata as metadata
import importlib.util
import json
import os
from pathlib import Path
import re
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import workspace_subdir


LOCAL_PACKAGES = ("isaaclab", "isaaclab_tasks", "isaaclab_rl", "isaaclab_assets", "isaaclab_mimic")
TRAINER_MODULES = ("rsl_rl", "rl_games", "skrl")
TRAIN_SCRIPTS = (
    "scripts/reinforcement_learning/rsl_rl/train.py",
    "scripts/reinforcement_learning/rl_games/train.py",
    "scripts/reinforcement_learning/skrl/train.py",
)


def _dist_info(package: str) -> dict[str, Any]:
    names = {package, package.replace("_", "-")}
    for name in names:
        try:
            dist = metadata.distribution(name)
            direct_url = dist.read_text("direct_url.json")
            return {
                "installed": True,
                "distribution_name": dist.metadata.get("Name", name),
                "version": dist.version,
                "location": str(Path(str(dist.locate_file(""))).resolve()),
                "editable": bool(direct_url and '"editable": true' in direct_url),
                "direct_url": json.loads(direct_url) if direct_url else None,
            }
        except metadata.PackageNotFoundError:
            continue
    return {"installed": False}


def _module_info(module: str) -> dict[str, Any]:
    spec = importlib.util.find_spec(module)
    return {
        "importable": spec is not None,
        "origin": getattr(spec, "origin", None) if spec else None,
    }


def _extract_registered_tasks(isaaclab_root: Path) -> list[dict[str, str]]:
    tasks_root = isaaclab_root / "source/isaaclab_tasks/isaaclab_tasks"
    records: list[dict[str, str]] = []
    if not tasks_root.exists():
        return records
    pattern = re.compile(r'id="([^"]+)"|id=\'([^\']+)\'')
    for path in tasks_root.rglob("__init__.py"):
        text = path.read_text(encoding="utf-8", errors="replace")
        if "gym.register" not in text:
            continue
        for match in pattern.finditer(text):
            task_id = match.group(1) or match.group(2)
            records.append({"task_id": task_id, "file": str(path)})
    return sorted(records, key=lambda item: item["task_id"])


def _read_metadata_training_requirements(isaaclab_root: Path) -> dict[str, list[str]]:
    requires = isaaclab_root / "source/isaaclab_rl/isaaclab_rl.egg-info/requires.txt"
    setup_py = isaaclab_root / "source/isaaclab_rl/setup.py"
    result: dict[str, list[str]] = {"rsl_rl": [], "rl_games": [], "skrl": []}
    for path in (requires, setup_py):
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for line in text.splitlines():
            clean = line.strip().strip("\"',")
            if "rsl-rl-lib" in clean or "onnxscript" in clean:
                result["rsl_rl"].append(clean)
            if "rl-games" in clean or clean == "gym":
                result["rl_games"].append(clean)
            if "skrl" in clean:
                result["skrl"].append(clean)
    return {key: sorted(set(values)) for key, values in result.items()}


def build_payload() -> dict[str, Any]:
    isaaclab_root = Path(os.environ.get("ISAACLAB_ROOT", "/home/kaiwen/allgaits_workspace/external/IsaacLab"))
    source_root = isaaclab_root / "source"
    installed_packages = {
        package: {**_dist_info(package), **_module_info(package)}
        for package in LOCAL_PACKAGES
    }
    missing_local_extensions = [
        package
        for package in LOCAL_PACKAGES
        if (source_root / package).exists() and not installed_packages[package]["installed"]
    ]
    trainer_modules = {name: _module_info(name) for name in TRAINER_MODULES}
    missing_trainer_backends = [name for name, info in trainer_modules.items() if not info["importable"]]
    train_scripts = {
        script: {
            "exists": (isaaclab_root / script).exists(),
            "path": str(isaaclab_root / script),
        }
        for script in TRAIN_SCRIPTS
    }
    task_records = _extract_registered_tasks(isaaclab_root)
    candidate_tasks = [
        record
        for record in task_records
        if record["task_id"] in {"Isaac-Cartpole-v0", "Isaac-Cartpole-Direct-v0"}
        or "Unitree-Go2" in record["task_id"]
    ]
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "python": sys.executable,
        "isaaclab_root": str(isaaclab_root),
        "installed_packages": installed_packages,
        "missing_local_extensions": missing_local_extensions,
        "trainer_modules": trainer_modules,
        "missing_trainer_backends": missing_trainer_backends,
        "candidate_train_scripts": train_scripts,
        "candidate_tasks_from_registry": candidate_tasks,
        "metadata_training_requirements": _read_metadata_training_requirements(isaaclab_root),
        "safe_local_editable_install_plan": [
            {
                "package": package,
                "source_path": str(source_root / package),
                "command": f"python -m pip install -e {source_root / package} --no-deps",
                "reason": "local Isaac Lab source extension is present but not installed in the active environment",
            }
            for package in missing_local_extensions
        ],
        "unsafe_items": [
            "do not run trainer scripts while trainer backend modules are missing",
            "do not call gym.make or parse_env_cfg in normal pytest",
            "do not repair packaging or psutil without a separate runtime-triggered decision report",
        ],
    }


def _write_markdown(path: Path, payload: dict[str, Any]) -> None:
    lines = [
        "# Isaac Lab Task and Trainer Package Audit",
        "",
        f"- generated: {payload['generated']}",
        f"- python: {payload['python']}",
        f"- isaaclab_root: {payload['isaaclab_root']}",
        f"- missing_local_extensions: {payload['missing_local_extensions']}",
        f"- missing_trainer_backends: {payload['missing_trainer_backends']}",
        "",
        "## Candidate Train Scripts",
    ]
    for script, info in payload["candidate_train_scripts"].items():
        lines.append(f"- {script}: exists={info['exists']}")
    lines.append("")
    lines.append("## Candidate Tasks")
    for record in payload["candidate_tasks_from_registry"]:
        lines.append(f"- {record['task_id']} ({record['file']})")
    lines.append("")
    lines.append("## Decision")
    if payload["missing_trainer_backends"]:
        lines.append("Official trainer smoke remains blocked until trainer backend dependencies are repaired by a narrow, documented gate.")
    else:
        lines.append("Trainer modules are importable; a separate runtime plan is still required before launching Isaac.")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    payload = build_payload()
    report_dir = workspace_subdir("reports/p6_1")
    json_path = report_dir / "isaaclab_task_trainer_package_audit.json"
    md_path = report_dir / "isaaclab_task_trainer_package_audit.md"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    _write_markdown(md_path, payload)
    print(json.dumps(payload, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
