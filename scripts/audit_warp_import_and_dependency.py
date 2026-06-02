#!/usr/bin/env python3
"""Audit missing Warp import and local dependency metadata for P6.4.2.

This script is read-only: it does not launch Isaac Sim, run training, or install packages.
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
DEFAULT_CANONICAL = Path("/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions")
CANONICAL_WORKSPACE_ROOT = Path(os.environ.get("CANONICAL_WORKSPACE_ROOT") or DEFAULT_CANONICAL)
ALLGAITS_WORKSPACE_ROOT = Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT") or os.environ.get("WORKSPACE_ROOT") or CANONICAL_WORKSPACE_ROOT)
ISAACLAB_ROOT = Path(os.environ.get("ISAACLAB_ROOT") or ALLGAITS_WORKSPACE_ROOT / "external/IsaacLab")
REPORT_DIR = CANONICAL_WORKSPACE_ROOT / "reports/p6_4_2"
LOG_DIR = CANONICAL_WORKSPACE_ROOT / "logs/p6_4_2"
KEYWORDS = ("warp", "warp-lang", "nvidia warp", "omni.warp", "import warp")
SEARCH_ROOTS = [
    ISAACLAB_ROOT / "source",
    ISAACLAB_ROOT / "scripts",
    ISAACLAB_ROOT / "docs",
    REPO_ROOT / "src/allgaits",
    REPO_ROOT / "configs",
    REPO_ROOT / "scripts",
]
METADATA_PATTERNS = ("setup.py", "pyproject.toml", "requirements", "requires.txt", "PKG-INFO", "extension.toml")


def _run_pip_show(packages: list[str]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for package in packages:
        proc = subprocess.run(
            [sys.executable, "-m", "pip", "show", package],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        result[package] = {
            "returncode": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "installed": proc.returncode == 0,
        }
    return result


def _import_module_probe(name: str, do_import: bool = True) -> dict[str, Any]:
    probe = {"module": name, "find_spec": False, "imported": False, "version": None, "exception_type": None, "exception_message": None}
    try:
        spec = importlib.util.find_spec(name)
        probe["find_spec"] = spec is not None
        probe["origin"] = getattr(spec, "origin", None) if spec is not None else None
    except Exception as exc:
        probe["exception_type"] = type(exc).__name__
        probe["exception_message"] = str(exc)
        return probe
    if do_import:
        try:
            module = importlib.import_module(name)
            probe["imported"] = True
            probe["version"] = getattr(module, "__version__", None)
            probe["file"] = getattr(module, "__file__", None)
        except Exception as exc:
            probe["exception_type"] = type(exc).__name__
            probe["exception_message"] = str(exc)
    return probe


def _iter_text_files(root: Path):
    if not root.exists():
        return
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = str(path)
        if any(part in rel for part in ("/__pycache__/", "/.git/", "/_build/", "/node_modules/")):
            continue
        if path.stat().st_size > 2_000_000:
            continue
        yield path


def _search_keyword_hits() -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for root in SEARCH_ROOTS:
        for path in _iter_text_files(root) or []:
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue
            lower = text.lower()
            if not any(k in lower for k in KEYWORDS):
                continue
            for lineno, line in enumerate(text.splitlines(), start=1):
                line_lower = line.lower()
                if any(k in line_lower for k in KEYWORDS):
                    hits.append({"path": str(path), "line": lineno, "text": line.strip()[:300]})
                    if len(hits) >= 500:
                        return hits
    return hits


def _is_metadata_hit(hit: dict[str, Any]) -> bool:
    path = Path(hit["path"])
    name = path.name
    return any(pattern in name for pattern in METADATA_PATTERNS) or "/docs/requirements" in hit["path"]


def _load_traceback_summary() -> dict[str, Any]:
    path = CANONICAL_WORKSPACE_ROOT / "reports/p6_4_2/warp_import_traceback_before_fix.json"
    if not path.exists():
        return {"available": False, "path": str(path)}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"available": False, "path": str(path), "error": f"{type(exc).__name__}: {exc}"}
    summary = {"available": True, "path": str(path), "entries": {}}
    for name, item in data.get("entries", {}).items():
        tb = item.get("traceback") or ""
        lines = [line for line in tb.splitlines() if "warp" in line or "allgaits_go2" in line or "isaaclab/utils/array.py" in line]
        summary["entries"][name] = {
            "exception_type": item.get("exception_type"),
            "exception_message": item.get("exception_message"),
            "summary_lines": lines[-12:],
        }
    return summary


def build_payload() -> dict[str, Any]:
    warp_probe = _import_module_probe("warp", do_import=True)
    # Do not import omni.warp; just check availability to avoid extension side effects.
    omni_warp_probe = _import_module_probe("omni.warp", do_import=False)
    pip_show = _run_pip_show(["warp", "warp-lang", "nvidia-warp"])
    hits = _search_keyword_hits()
    metadata_hits = [hit for hit in hits if _is_metadata_hit(hit) and "warp" in hit["text"].lower()]
    import_hits = [hit for hit in hits if "import warp" in hit["text"].lower()]
    warp_lang_hits = [hit for hit in metadata_hits if "warp-lang" in hit["text"].lower()]

    metadata_confirmed = bool(warp_lang_hits)
    version_constraint = None
    if metadata_confirmed:
        # Current local metadata records an unpinned requirement string, e.g. "warp-lang".
        constraints = sorted({hit["text"] for hit in warp_lang_hits})
        pinned = [line for line in constraints if any(op in line for op in ("==", ">=", "<=", "~=", "<", ">"))]
        version_constraint = pinned[0] if pinned else "none/unpinned; exact requirement string is warp-lang"

    missing_module = None
    if not warp_probe.get("imported"):
        missing_module = "warp" if warp_probe.get("exception_type") == "ModuleNotFoundError" else warp_probe.get("module")

    lazy_import_candidate = {
        "registration_package_import_is_lazy": True,
        "entry_point_cfg_modules_require_real_isaaclab_dependencies": True,
        "safe_lazy_import_only_fix": False,
        "reason": "registered env/agent cfg entry points are expected to import real Isaac Lab config classes; hiding ImportError would fake trainer compatibility",
    }
    recommended_fix = "metadata_confirmed_dependency_install" if missing_module == "warp" and metadata_confirmed else "blocked_provider_unclear"
    uncertainty = []
    if metadata_confirmed and version_constraint and version_constraint.startswith("none/unpinned"):
        uncertainty.append("local metadata confirms package name but no version pin")
    if not metadata_confirmed:
        uncertainty.append("no local warp-lang metadata confirmation found")
    if omni_warp_probe.get("find_spec"):
        uncertainty.append("omni.warp spec exists but was not imported by this safe audit")

    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "python_executable": sys.executable,
        "repo_root": str(REPO_ROOT),
        "canonical_workspace_root": str(CANONICAL_WORKSPACE_ROOT),
        "isaaclab_root": str(ISAACLAB_ROOT),
        "missing_module": missing_module,
        "warp_import_probe": warp_probe,
        "omni_warp_probe_find_spec_only": omni_warp_probe,
        "pip_show": pip_show,
        "import_stack_summary": _load_traceback_summary(),
        "package_candidates": ["warp-lang", "warp", "nvidia-warp"],
        "metadata_confirmed_provider": "NVIDIA Warp via warp-lang" if metadata_confirmed else None,
        "package_provider": "NVIDIA Warp" if metadata_confirmed else None,
        "metadata_confirmed_package": "warp-lang" if metadata_confirmed else None,
        "version_constraint": version_constraint,
        "source_evidence_files": warp_lang_hits[:50],
        "import_warp_evidence_files": import_hits[:50],
        "safe_install_allowed": bool(metadata_confirmed and missing_module == "warp"),
        "lazy_import_candidate": lazy_import_candidate,
        "recommended_fix": recommended_fix,
        "uncertainty": uncertainty,
        "all_keyword_hits_count": len(hits),
    }


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Warp Import Dependency Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- missing_module: `{payload['missing_module']}`",
        f"- metadata_confirmed_provider: `{payload['metadata_confirmed_provider']}`",
        f"- metadata_confirmed_package: `{payload['metadata_confirmed_package']}`",
        f"- version_constraint: `{payload['version_constraint']}`",
        f"- safe_install_allowed: `{payload['safe_install_allowed']}`",
        f"- recommended_fix: `{payload['recommended_fix']}`",
        "",
        "## Warp Import Probe",
        "",
        f"- imported: `{payload['warp_import_probe'].get('imported')}`",
        f"- exception: `{payload['warp_import_probe'].get('exception_type')}: {payload['warp_import_probe'].get('exception_message')}`",
        "",
        "## Metadata Evidence",
        "",
    ]
    for hit in payload.get("source_evidence_files", [])[:20]:
        lines.append(f"- `{hit['path']}:{hit['line']}`: {hit['text']}")
    lines += [
        "",
        "## Import Evidence",
        "",
    ]
    for hit in payload.get("import_warp_evidence_files", [])[:20]:
        lines.append(f"- `{hit['path']}:{hit['line']}`: {hit['text']}")
    lines += [
        "",
        "## Uncertainty",
        "",
    ]
    for item in payload.get("uncertainty", []):
        lines.append(f"- {item}")
    lines += [
        "",
        "This audit did not launch Isaac Sim, run training, install packages, create checkpoints, or modify dependencies.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    payload = build_payload()
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "warp_import_dependency_audit.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (REPORT_DIR / "warp_import_dependency_audit.md").write_text(_markdown(payload), encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
