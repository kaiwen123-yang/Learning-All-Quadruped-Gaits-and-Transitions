#!/usr/bin/env python3
"""Audit Isaac Lab trainer backend dependencies without launching Isaac Sim."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
import importlib.metadata as metadata
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any, Iterable


REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import workspace_subdir


BACKEND_MODULES = ("rsl_rl", "rl_games", "skrl")
DISTRIBUTION_NAMES = ("rsl-rl-lib", "rsl_rl", "rl-games", "skrl", "onnxscript", "isaaclab_rl")
TRAIN_SCRIPT_RELATIVE = (
    "scripts/reinforcement_learning/rsl_rl/train.py",
    "scripts/reinforcement_learning/rl_games/train.py",
    "scripts/reinforcement_learning/skrl/train.py",
)


@dataclass(frozen=True)
class Evidence:
    file: str
    detail: str


def _workspace_root() -> Path:
    if value := os.environ.get("ALLGAITS_WORKSPACE_ROOT"):
        return Path(value)
    if value := os.environ.get("CANONICAL_WORKSPACE_ROOT"):
        return Path(value)
    return Path("/home/kaiwen/allgaits_workspace")


def _isaaclab_root() -> Path:
    if value := os.environ.get("ISAACLAB_ROOT"):
        return Path(value)
    return _workspace_root() / "external" / "IsaacLab"


def _module_status(name: str) -> dict[str, Any]:
    spec = importlib.util.find_spec(name)
    return {
        "module": name,
        "importable": spec is not None,
        "origin": getattr(spec, "origin", None) if spec else None,
    }


def _distribution_status(name: str) -> dict[str, Any]:
    try:
        dist = metadata.distribution(name)
    except metadata.PackageNotFoundError:
        return {"distribution": name, "installed": False}
    direct_url_text = dist.read_text("direct_url.json")
    return {
        "distribution": name,
        "installed": True,
        "name": dist.metadata.get("Name", name),
        "version": dist.version,
        "location": str(Path(str(dist.locate_file(""))).resolve()),
        "direct_url": json.loads(direct_url_text) if direct_url_text else None,
    }


def _read(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def _extract_train_imports(path: Path) -> list[str]:
    text = _read(path)
    imports: list[str] = []
    for line in text.splitlines():
        clean = line.strip()
        if clean.startswith("import ") or clean.startswith("from "):
            if any(name in clean for name in BACKEND_MODULES) or "metadata.version" in clean:
                imports.append(clean)
    return imports


def _local_metadata_files(isaaclab_root: Path) -> list[Path]:
    candidates = [
        isaaclab_root / "source" / "isaaclab_rl" / "setup.py",
        isaaclab_root / "source" / "isaaclab_rl" / "isaaclab_rl.egg-info" / "requires.txt",
        isaaclab_root / "scripts" / "reinforcement_learning" / "rsl_rl" / "train.py",
        isaaclab_root / "scripts" / "reinforcement_learning" / "rl_games" / "train.py",
        isaaclab_root / "scripts" / "reinforcement_learning" / "skrl" / "train.py",
    ]
    return [path for path in candidates if path.exists()]


def _scan_rsl_rl_evidence(isaaclab_root: Path) -> tuple[list[Evidence], dict[str, str]]:
    evidence: list[Evidence] = []
    constraints: dict[str, str] = {}
    for path in _local_metadata_files(isaaclab_root):
        text = _read(path)
        rel = str(path)
        if "rsl-rl-lib==3.1.2" in text:
            evidence.append(Evidence(rel, "declares rsl-rl-lib==3.1.2"))
            constraints["rsl-rl-lib"] = "rsl-rl-lib==3.1.2"
        if "onnxscript>=0.5" in text:
            evidence.append(Evidence(rel, "declares onnxscript>=0.5"))
            constraints["onnxscript"] = "onnxscript>=0.5"
        if 'metadata.version("rsl-rl-lib")' in text or "metadata.version('rsl-rl-lib')" in text:
            evidence.append(Evidence(rel, "train.py checks rsl-rl-lib distribution version"))
        if "rsl_rl.runners" in text:
            evidence.append(Evidence(rel, "train.py imports rsl_rl.runners"))
        if "3.0.1" in text and "rsl-rl-lib" in text:
            evidence.append(Evidence(rel, "train.py requires rsl-rl-lib >= 3.0.1"))
    return evidence, constraints


def _pip_show(names: Iterable[str]) -> dict[str, dict[str, Any]]:
    results: dict[str, dict[str, Any]] = {}
    for name in names:
        proc = subprocess.run(
            [sys.executable, "-m", "pip", "show", name],
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        results[name] = {
            "returncode": proc.returncode,
            "installed": proc.returncode == 0,
            "stdout": proc.stdout.strip(),
            "stderr": proc.stderr.strip(),
        }
    return results


def build_payload() -> dict[str, Any]:
    isaaclab_root = _isaaclab_root()
    module_status = {name: _module_status(name) for name in BACKEND_MODULES}
    distribution_status = {name: _distribution_status(name) for name in DISTRIBUTION_NAMES}
    missing = [name for name, status in module_status.items() if not status["importable"]]
    rsl_evidence, rsl_constraints = _scan_rsl_rl_evidence(isaaclab_root)
    rsl_installed = module_status["rsl_rl"]["importable"] and distribution_status["rsl-rl-lib"]["installed"]
    safe_install_allowed = (
        not rsl_installed
        and rsl_constraints.get("rsl-rl-lib") == "rsl-rl-lib==3.1.2"
        and rsl_constraints.get("onnxscript") == "onnxscript>=0.5"
        and any("rsl_rl.runners" in item.detail for item in rsl_evidence)
    )
    recommended_backend = "rsl_rl" if (rsl_installed or safe_install_allowed) else None
    exact_candidates = []
    if safe_install_allowed:
        exact_candidates.append(
            {
                "backend": "rsl_rl",
                "commands": [
                    'python -m pip install "rsl-rl-lib==3.1.2" "onnxscript>=0.5"',
                ],
                "reason": "local isaaclab_rl metadata pins rsl-rl-lib and requires onnxscript for the RSL-RL backend",
            }
        )
    unsafe_unknowns = [
        "do not use ./isaaclab.sh -i rsl_rl because that wrapper can run broader system/CUDA/Torch installers",
        "do not install rl_games in this gate because local metadata uses a git dependency",
        "do not install skrl in this gate because RSL-RL has a stronger exact local pin",
        "do not repair packaging or psutil conflicts unless a separate runtime-triggered decision report is written",
    ]
    train_scripts = {}
    for rel in TRAIN_SCRIPT_RELATIVE:
        path = isaaclab_root / rel
        train_scripts[rel] = {
            "exists": path.exists(),
            "path": str(path),
            "backend_imports": _extract_train_imports(path),
        }
    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "python": sys.executable,
        "repo_root": str(REPO_ROOT),
        "workspace_root": str(_workspace_root()),
        "isaaclab_root": str(isaaclab_root),
        "trainer_backend_status": {
            "modules": module_status,
            "distributions": distribution_status,
            "pip_show": _pip_show(DISTRIBUTION_NAMES),
        },
        "missing_backends": missing,
        "recommended_backend": recommended_backend,
        "exact_package_candidates": exact_candidates,
        "version_constraints": rsl_constraints,
        "evidence_files": [asdict(item) for item in rsl_evidence],
        "official_train_scripts": train_scripts,
        "safe_install_allowed": safe_install_allowed,
        "unsafe_unknowns": unsafe_unknowns,
    }


def render_markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# P6.4 Trainer Backend Dependency Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- python: `{payload['python']}`",
        f"- isaaclab_root: `{payload['isaaclab_root']}`",
        f"- recommended_backend: `{payload['recommended_backend']}`",
        f"- safe_install_allowed: `{payload['safe_install_allowed']}`",
        f"- missing_backends: `{payload['missing_backends']}`",
        "",
        "## Backend Modules",
    ]
    for name, info in payload["trainer_backend_status"]["modules"].items():
        lines.append(f"- `{name}`: importable=`{info['importable']}`, origin=`{info['origin']}`")
    lines.extend(["", "## Distributions"])
    for name, info in payload["trainer_backend_status"]["distributions"].items():
        lines.append(f"- `{name}`: installed=`{info['installed']}`, version=`{info.get('version')}`")
    lines.extend(["", "## Exact Package Candidates"])
    if payload["exact_package_candidates"]:
        for candidate in payload["exact_package_candidates"]:
            lines.append(f"- backend: `{candidate['backend']}`")
            for command in candidate["commands"]:
                lines.append(f"  - `{command}`")
            lines.append(f"  - reason: {candidate['reason']}")
    else:
        lines.append("- none")
    lines.extend(["", "## Evidence"])
    for item in payload["evidence_files"]:
        lines.append(f"- `{item['file']}`: {item['detail']}")
    lines.extend(["", "## Safety Notes"])
    for item in payload["unsafe_unknowns"]:
        lines.append(f"- {item}")
    return "\n".join(lines) + "\n"


def main() -> int:
    payload = build_payload()
    report_dir = workspace_subdir("reports/p6_4")
    log_dir = workspace_subdir("logs/p6_4")
    json_path = report_dir / "trainer_backend_dependency_audit.json"
    md_path = report_dir / "trainer_backend_dependency_audit.md"
    log_path = log_dir / "trainer_backend_dependency_audit.log"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(payload), encoding="utf-8")
    log_path.write_text(
        "\n".join(
            [
                f"generated={payload['generated']}",
                f"recommended_backend={payload['recommended_backend']}",
                f"safe_install_allowed={payload['safe_install_allowed']}",
                f"missing_backends={payload['missing_backends']}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
