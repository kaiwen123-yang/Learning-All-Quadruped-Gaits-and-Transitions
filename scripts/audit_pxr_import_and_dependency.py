#!/usr/bin/env python3
"""Audit pxr imports and local dependency metadata for P6.4.3.

This script is read-only: it does not launch Isaac Sim, run training, or
install packages.
"""

from __future__ import annotations

from datetime import datetime
import importlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
CANONICAL_WORKSPACE_ROOT = Path(
    os.environ.get("CANONICAL_WORKSPACE_ROOT")
    or os.environ.get("ALLGAITS_WORKSPACE_ROOT")
    or os.environ.get("WORKSPACE_ROOT")
    or REPO_ROOT
)
ASCII_WORKSPACE_ROOT = Path(
    os.environ.get("ALLGAITS_WORKSPACE_ROOT")
    or os.environ.get("WORKSPACE_ROOT")
    or "/home/kaiwen/allgaits_workspace"
)
ISAACLAB_ROOT = Path(os.environ.get("ISAACLAB_ROOT") or ASCII_WORKSPACE_ROOT / "external/IsaacLab")
REPORT_DIR = CANONICAL_WORKSPACE_ROOT / "reports/p6_4_3"
LOG_DIR = CANONICAL_WORKSPACE_ROOT / "logs/p6_4_3"
SEARCH_ROOTS = [
    ISAACLAB_ROOT / "source",
    ISAACLAB_ROOT / "scripts",
    ISAACLAB_ROOT / "docs",
    ISAACLAB_ROOT / "_isaac_sim",
    REPO_ROOT / "src/allgaits",
    REPO_ROOT / "configs",
    REPO_ROOT / "scripts",
]
KEYWORDS = ("from pxr", "import pxr", "pxr", "usd-core", "openusd", "usd-python", "omni.usd", "Pixar")
PACKAGE_PROBES = ["pxr", "usd-core", "openusd", "usd-python", "isaacsim", "isaacsim-core", "isaacsim-rl", "isaacsim-kernel"]


def _import_probe() -> dict[str, Any]:
    result = {"find_spec": False, "import_pxr": False, "import_Usd": False, "import_UsdGeom": False}
    try:
        spec = importlib.util.find_spec("pxr")
        result["find_spec"] = spec is not None
        result["origin"] = getattr(spec, "origin", None) if spec else None
        pxr = importlib.import_module("pxr")
        result["import_pxr"] = True
        result["file"] = getattr(pxr, "__file__", None)
        from pxr import Usd, UsdGeom  # noqa: F401

        result["import_Usd"] = True
        result["import_UsdGeom"] = True
    except Exception as exc:
        result["exception_type"] = type(exc).__name__
        result["exception_message"] = str(exc)
    return result


def _pip_show(packages: list[str]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for package in packages:
        proc = subprocess.run(
            [sys.executable, "-m", "pip", "show", package],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        output[package] = {
            "installed": proc.returncode == 0,
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
        }
    return output


def _iter_text_files(root: Path):
    if not root.exists():
        return
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in {".git", "__pycache__", ".pytest_cache", ".mypy_cache"} for part in path.parts):
            continue
        if path.suffix.lower() in {
            ".pyc",
            ".so",
            ".dll",
            ".png",
            ".jpg",
            ".jpeg",
            ".dae",
            ".usd",
            ".usda",
            ".usdc",
            ".zip",
            ".npz",
            ".svg",
        }:
            continue
        try:
            if path.stat().st_size > 2_000_000:
                continue
        except OSError:
            continue
        yield path


def _search_files() -> list[dict[str, Any]]:
    matches: list[dict[str, Any]] = []
    for root in SEARCH_ROOTS:
        for path in _iter_text_files(root) or []:
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            lower = text.lower()
            if not any(keyword.lower() in lower for keyword in KEYWORDS):
                continue
            hit_lines = []
            for lineno, line in enumerate(text.splitlines(), start=1):
                if any(keyword.lower() in line.lower() for keyword in KEYWORDS):
                    hit_lines.append({"line": lineno, "text": line.strip()[:240]})
                if len(hit_lines) >= 12:
                    break
            matches.append({"path": str(path), "hits": hit_lines})
    return matches


def _metadata_provider(matches: list[dict[str, Any]]) -> tuple[str | None, str | None, str | None, list[str]]:
    evidence: list[str] = []
    provider = None
    package = None
    constraint = None
    metadata_names = ("setup.py", "pyproject.toml", "requirements", "requires.txt", "PKG-INFO", "extension.toml")
    for match in matches:
        path = match["path"]
        name = Path(path).name
        if not any(token in name for token in metadata_names):
            continue
        for hit in match["hits"]:
            text = hit["text"]
            lower = text.lower()
            if any(pkg in lower for pkg in ("pxr", "usd-core", "openusd", "usd-python")):
                evidence.append(f"{path}:{hit['line']} {text}")
                if "usd-core" in lower:
                    provider = "metadata_mentions_usd_core"
                    package = "usd-core"
                    constraint = text
                elif "openusd" in lower:
                    provider = "metadata_mentions_openusd"
                    package = "openusd"
                    constraint = text
                elif "usd-python" in lower:
                    provider = "metadata_mentions_usd_python"
                    package = "usd-python"
                    constraint = text
                elif "pxr" in lower:
                    provider = "metadata_mentions_pxr_without_package"
                    package = "pxr"
                    constraint = text
    return provider, package, constraint, evidence


def _entrypoint_audit_summary() -> dict[str, Any] | None:
    path = REPORT_DIR / "pxr_import_entrypoints.json"
    if not path.exists():
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None
    return {
        "status": payload.get("status"),
        "classification": payload.get("classification"),
        "entrypoints": [
            {
                "name": item.get("name"),
                "passed": item.get("passed"),
                "exception": (item.get("parsed") or {}).get("exception_message"),
            }
            for item in payload.get("entrypoints", [])
        ],
    }


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# PXR Import Dependency Audit P6.4.3",
        "",
        f"- generated: `{payload['generated']}`",
        f"- missing_module: `{payload['missing_module']}`",
        f"- recommended_fix: `{payload['recommended_fix']}`",
        f"- metadata_confirmed_provider: `{payload['metadata_confirmed_provider']}`",
        f"- package: `{payload['package']}`",
        f"- version_constraint: `{payload['version_constraint']}`",
        f"- safe_install_allowed: `{payload['safe_install_allowed']}`",
        f"- wrapper_path_candidate: `{payload['wrapper_path_candidate']}`",
        f"- lazy_import_candidate: `{payload['lazy_import_candidate']}`",
        f"- uncertainty: `{payload['uncertainty']}`",
        "",
        "## Import Probe",
        "",
        f"- import_pxr: `{payload['import_probe'].get('import_pxr')}`",
        f"- import_Usd: `{payload['import_probe'].get('import_Usd')}`",
        f"- import_UsdGeom: `{payload['import_probe'].get('import_UsdGeom')}`",
        f"- exception: `{payload['import_probe'].get('exception_type')}: {payload['import_probe'].get('exception_message')}`",
        "",
        "## Evidence",
    ]
    for item in payload["source_evidence_files"][:30]:
        lines.append(f"- `{item}`")
    lines.extend(
        [
            "",
            "No `pxr`, `usd-core`, `openusd`, or `usd-python` install is authorized by this audit.",
            "This audit does not launch Isaac Sim, run PPO, train, or create checkpoints.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    matches = _search_files()
    provider, package, constraint, metadata_evidence = _metadata_provider(matches)
    source_evidence = []
    for match in matches:
        for hit in match["hits"][:4]:
            source_evidence.append(f"{match['path']}:{hit['line']} {hit['text']}")
    import_probe = _import_probe()
    pip_show = _pip_show(PACKAGE_PROBES)
    installed_isaacsim = {
        name: data["stdout"].splitlines()
        for name, data in pip_show.items()
        if name.startswith("isaacsim") and data["installed"]
    }
    entrypoint_summary = _entrypoint_audit_summary()

    safe_install_allowed = False
    recommended_fix = "blocked"
    wrapper_path_candidate = bool(entrypoint_summary and entrypoint_summary.get("classification") == "wrapper_path_issue")
    if wrapper_path_candidate:
        recommended_fix = "wrapper_path_fix"
    elif import_probe.get("import_Usd") and import_probe.get("import_UsdGeom"):
        recommended_fix = "no_pxr_fix_needed"
    elif provider and package and package not in {"pxr"}:
        recommended_fix = "metadata_review_required_before_install"
    else:
        recommended_fix = "blocked_provider_not_metadata_confirmed"

    payload = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "sys_executable": sys.executable,
        "python_version": sys.version.split()[0],
        "missing_module": "pxr" if not import_probe.get("import_pxr") else None,
        "import_stack_summary": "P6.4.2/P6.4.3 discovery fails through isaaclab.utils.mesh: from pxr import Usd, UsdGeom",
        "package_candidates": PACKAGE_PROBES,
        "metadata_confirmed_provider": provider,
        "package": package,
        "version_constraint": constraint,
        "metadata_evidence": metadata_evidence,
        "source_evidence_files": source_evidence,
        "installed_isaacsim_packages": installed_isaacsim,
        "entrypoint_audit_summary": entrypoint_summary,
        "wrapper_path_candidate": wrapper_path_candidate,
        "safe_install_allowed": safe_install_allowed,
        "lazy_import_candidate": False,
        "recommended_fix": recommended_fix,
        "uncertainty": "medium; pxr appears to be Isaac Sim/USD runtime-path related, but no local standalone package provider is metadata-confirmed",
        "import_probe": import_probe,
        "pip_show": pip_show,
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
    }
    (REPORT_DIR / "pxr_import_dependency_audit.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (REPORT_DIR / "pxr_import_dependency_audit.md").write_text(_markdown(payload), encoding="utf-8")
    print(json.dumps(payload, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
