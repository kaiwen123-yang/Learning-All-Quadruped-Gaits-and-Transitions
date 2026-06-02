#!/usr/bin/env python3
"""Audit local Isaac Sim extension-cache PXR providers without launching Kit."""

from __future__ import annotations

from datetime import datetime
import importlib.metadata
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[1]
WORKSPACE_ROOT = Path(
    os.environ.get("CANONICAL_WORKSPACE_ROOT")
    or os.environ.get("ALLGAITS_WORKSPACE_ROOT")
    or "/home/kaiwen/allgaits_workspace"
)
CONDA_PREFIX = Path(
    os.environ.get("CONDA_PREFIX")
    or "/home/kaiwen/miniconda3/envs/allgaits-isaaclab-py311"
)
SITE_PACKAGES = CONDA_PREFIX / "lib/python3.11/site-packages"
REPORT_DIR = WORKSPACE_ROOT / "reports/megarun_p6_4_4_to_p6_5"
LOG_DIR = WORKSPACE_ROOT / "logs/megarun_p6_4_4_to_p6_5"


def _exists(path: Path) -> bool:
    try:
        return path.exists()
    except OSError:
        return False


def _first_existing(pattern: str) -> Path | None:
    matches = sorted(SITE_PACKAGES.glob(pattern))
    return matches[0] if matches else None


def _dist_metadata(name: str) -> dict[str, Any]:
    try:
        dist = importlib.metadata.distribution(name)
    except importlib.metadata.PackageNotFoundError:
        normalized = name.replace("-", "_").replace(".", "_").lower()
        candidates = sorted(SITE_PACKAGES.glob(f"{normalized}-*.dist-info"))
        if not candidates:
            return {"installed": False}
        dist_info = candidates[0]
        text = _read_head(dist_info / "METADATA", limit=120000) or ""
        fields: dict[str, str] = {}
        requires: list[str] = []
        for line in text.splitlines():
            if line.startswith("Requires-Dist:"):
                requires.append(line.partition(":")[2].strip())
            elif ":" in line:
                key, _, value = line.partition(":")
                if key in {"Name", "Version", "Summary"}:
                    fields[key] = value.strip()
        return {
            "installed": True,
            "version": fields.get("Version"),
            "name": fields.get("Name"),
            "summary": fields.get("Summary"),
            "requires": requires,
            "location": str(SITE_PACKAGES),
            "dist_info": str(dist_info),
            "source": "site_packages_dist_info_fallback",
        }
    metadata = dist.metadata
    requires = list(dist.requires or [])
    return {
        "installed": True,
        "version": dist.version,
        "name": metadata.get("Name"),
        "summary": metadata.get("Summary"),
        "requires": requires,
        "location": str(Path(str(dist.locate_file("")))),
    }


def _read_head(path: Path, limit: int = 20000) -> str | None:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:limit]
    except Exception:
        return None


def _probe_import(python: Path, pythonpath: list[Path], ld_paths: list[Path]) -> dict[str, Any]:
    code = """
import json
import os
import sys
result = {
    "executable": sys.executable,
    "pythonpath": os.environ.get("PYTHONPATH", ""),
    "ld_library_path": os.environ.get("LD_LIBRARY_PATH", ""),
    "ok_usd": False,
    "ok_physx_schema": False,
}
try:
    from pxr import Usd, UsdGeom
    result["ok_usd"] = True
except Exception as exc:
    result["usd_exception_type"] = type(exc).__name__
    result["usd_exception_message"] = str(exc)
try:
    from pxr import UsdPhysics, PhysxSchema
    result["ok_physx_schema"] = True
except Exception as exc:
    result["physx_exception_type"] = type(exc).__name__
    result["physx_exception_message"] = str(exc)
print(json.dumps(result, sort_keys=True))
"""
    env = os.environ.copy()
    if pythonpath:
        env["PYTHONPATH"] = os.pathsep.join(str(path) for path in pythonpath)
    if ld_paths:
        existing = env.get("LD_LIBRARY_PATH", "")
        parts = [str(path) for path in ld_paths]
        if existing:
            parts.append(existing)
        env["LD_LIBRARY_PATH"] = os.pathsep.join(parts)
    proc = subprocess.run(
        [str(python), "-c", code],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        env=env,
        timeout=120,
    )
    parsed: dict[str, Any] | None = None
    try:
        parsed = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception:
        parsed = None
    return {
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "parsed": parsed,
    }


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# Local Isaac Sim PXR Provider Audit",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- pxr_provider_present_on_disk: `{payload['pxr_provider_present_on_disk']}`",
        f"- provider_path: `{payload['provider_path']}`",
        f"- physx_schema_path: `{payload['physx_schema_path']}`",
        f"- provider_metadata_confirmed: `{payload['provider_metadata_confirmed']}`",
        f"- safe_install_allowed: `{payload['safe_install_allowed']}`",
        f"- recommended_fix_path: `{payload['recommended_fix_path']}`",
        "",
        "## Required Files",
    ]
    for item in payload["required_files"]:
        lines.append(f"- `{item['path']}`: `{item['exists']}`")
    lines.extend(
        [
            "",
            "## Scoped Import Probe",
            "",
            f"- default_conda_ok_usd: `{payload['default_conda_probe'].get('parsed', {}).get('ok_usd')}`",
            f"- scoped_ok_usd: `{payload['scoped_probe'].get('parsed', {}).get('ok_usd')}`",
            f"- scoped_ok_physx_schema: `{payload['scoped_probe'].get('parsed', {}).get('ok_physx_schema')}`",
            "",
            "No standalone `pxr`, `usd-core`, or `openusd` install is authorized by this audit.",
            "This audit does not launch Isaac Sim, instantiate an env, train, run PPO, or create checkpoints.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    provider = _first_existing("isaacsim/extscache/omni.usd.libs-*")
    physx_schema = _first_existing("isaacsim/extscache/omni.usd.schema.physx-*")
    required = []
    if provider:
        required.extend(
            [
                provider / "pxr/Usd/__init__.py",
                provider / "pxr/Usd/_usd.so",
                provider / "pxr/UsdGeom/__init__.py",
                provider / "pxr/UsdGeom/_usdGeom.so",
                provider / "bin/libusd_tf.so",
                provider / "bin/libusd_usd.so",
                provider / "bin/libusd_usdGeom.so",
            ]
        )
    if physx_schema:
        required.extend(
            [
                physx_schema / "pxr/PhysxSchema/__init__.py",
                physx_schema / "pxr/PhysxSchema/_physxSchema.so",
            ]
        )
    required_files = [{"path": str(path), "exists": _exists(path)} for path in required]

    extension_toml = provider / "config/extension.toml" if provider else None
    extension_text = _read_head(extension_toml) if extension_toml else None
    metadata = {
        "isaacsim": _dist_metadata("isaacsim"),
        "isaacsim-extscache-kit": _dist_metadata("isaacsim-extscache-kit"),
        "usd-core": _dist_metadata("usd-core"),
        "openusd": _dist_metadata("openusd"),
        "pxr": _dist_metadata("pxr"),
    }
    conda_python = CONDA_PREFIX / "bin/python"
    default_probe = _probe_import(conda_python, [], [])
    scoped_pythonpath = [path for path in (provider, physx_schema) if path]
    scoped_ld_paths: list[Path] = [CONDA_PREFIX / "lib"]
    if provider:
        scoped_ld_paths.extend([provider / "bin", provider / "bin/deps"])
    if physx_schema:
        scoped_ld_paths.extend([physx_schema / "bin", physx_schema / "bin/deps"])
    scoped_probe = _probe_import(conda_python, scoped_pythonpath, scoped_ld_paths)

    provider_ok = bool(provider and all(item["exists"] for item in required_files if "omni.usd.libs" in item["path"]))
    metadata_confirmed = bool(
        provider
        and metadata["isaacsim-extscache-kit"].get("installed")
        and extension_text
        and "Omni USD Libraries" in extension_text
        and "[[python.module]]" in extension_text
    )
    payload: dict[str, Any] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed" if provider_ok and metadata_confirmed else "failed",
        "conda_prefix": str(CONDA_PREFIX),
        "site_packages": str(SITE_PACKAGES),
        "provider_path": str(provider) if provider else None,
        "physx_schema_path": str(physx_schema) if physx_schema else None,
        "pxr_provider_present_on_disk": provider_ok,
        "provider_metadata_confirmed": metadata_confirmed,
        "required_files": required_files,
        "metadata": metadata,
        "extension_toml_path": str(extension_toml) if extension_toml else None,
        "extension_toml_excerpt": extension_text,
        "default_conda_probe": default_probe,
        "scoped_probe": scoped_probe,
        "safe_install_allowed": False,
        "recommended_fix_path": "applauncher_bootstrap_or_scoped_child_provider_path",
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
    }
    (REPORT_DIR / "local_isaacsim_pxr_provider_audit.json").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    (REPORT_DIR / "local_isaacsim_pxr_provider_audit.md").write_text(_markdown(payload), encoding="utf-8")
    (LOG_DIR / "local_isaacsim_pxr_provider_audit.log").write_text(
        json.dumps(payload, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
