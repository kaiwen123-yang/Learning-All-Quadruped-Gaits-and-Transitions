#!/usr/bin/env python3
"""Audit pxr visibility across Python entrypoints for P6.4.3.

This script is import-only. It does not create SimulationApp, run training,
perform PPO updates, or create checkpoints.
"""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import shlex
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


PROBE = r"""
import json
import os
import sys

result = {
    "executable": sys.executable,
    "python_version": sys.version.split()[0],
    "sys_path_count": len(sys.path),
    "sys_path_head": sys.path[:12],
    "pythonpath": os.environ.get("PYTHONPATH", ""),
    "pythonpath_head": os.environ.get("PYTHONPATH", "").split(os.pathsep)[:12],
    "import_pxr": False,
    "import_pxr_Usd": False,
    "import_pxr_UsdGeom": False,
    "exception_type": None,
    "exception_message": None,
}
try:
    import pxr  # noqa: F401

    result["import_pxr"] = True
    result["pxr_file"] = getattr(pxr, "__file__", None)
    try:
        from pxr import Usd  # noqa: F401

        result["import_pxr_Usd"] = True
    except Exception as exc:
        result["usd_exception_type"] = type(exc).__name__
        result["usd_exception_message"] = str(exc)
    try:
        from pxr import UsdGeom  # noqa: F401

        result["import_pxr_UsdGeom"] = True
    except Exception as exc:
        result["usdgeom_exception_type"] = type(exc).__name__
        result["usdgeom_exception_message"] = str(exc)
except Exception as exc:
    result["exception_type"] = type(exc).__name__
    result["exception_message"] = str(exc)

print("PXR_AUDIT_JSON=" + json.dumps(result, sort_keys=True))
raise SystemExit(0 if result["import_pxr_Usd"] and result["import_pxr_UsdGeom"] else 1)
"""


def _run(name: str, cmd: list[str], cwd: Path | None = None, timeout: int = 120) -> dict[str, Any]:
    env = os.environ.copy()
    env.setdefault("OMNI_KIT_ACCEPT_EULA", "YES")
    env.setdefault("ALLGAITS_WORKSPACE_ROOT", str(ASCII_WORKSPACE_ROOT))
    env.setdefault("CANONICAL_WORKSPACE_ROOT", str(CANONICAL_WORKSPACE_ROOT))
    env.setdefault("ISAACLAB_ROOT", str(ISAACLAB_ROOT))
    proc = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )
    parsed: dict[str, Any] | None = None
    for line in proc.stdout.splitlines():
        if "PXR_AUDIT_JSON=" in line:
            _, _, data = line.partition("PXR_AUDIT_JSON=")
            try:
                parsed = json.loads(data)
            except Exception:
                parsed = None
    return {
        "name": name,
        "command": cmd,
        "cwd": str(cwd) if cwd else None,
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "parsed": parsed,
        "passed": proc.returncode == 0 and bool(parsed and parsed.get("import_pxr_Usd") and parsed.get("import_pxr_UsdGeom")),
    }


def _markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# PXR Import Entrypoints Audit P6.4.3",
        "",
        f"- generated: `{payload['generated']}`",
        f"- status: `{payload['status']}`",
        f"- classification: `{payload['classification']}`",
        f"- training_loop_run: `{payload['training_loop_run']}`",
        f"- ppo_update_run: `{payload['ppo_update_run']}`",
        f"- checkpoint_created: `{payload['checkpoint_created']}`",
        "",
        "## Entrypoints",
    ]
    for result in payload["entrypoints"]:
        parsed = result.get("parsed") or {}
        lines.extend(
            [
                f"- {result['name']}: returncode=`{result['returncode']}`, passed=`{result['passed']}`",
                f"  - executable: `{parsed.get('executable')}`",
                f"  - import_pxr: `{parsed.get('import_pxr')}`",
                f"  - import_pxr_Usd: `{parsed.get('import_pxr_Usd')}`",
                f"  - import_pxr_UsdGeom: `{parsed.get('import_pxr_UsdGeom')}`",
                f"  - exception: `{parsed.get('exception_type')}: {parsed.get('exception_message')}`",
            ]
        )
    lines.extend(
        [
            "",
            "This audit only imports `pxr`, `pxr.Usd`, and `pxr.UsdGeom`; it does not launch Isaac Sim or train.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    entrypoints = [
        _run("system_python", ["python3", "-c", PROBE], cwd=REPO_ROOT),
        _run(
            "conda_python",
            [
                "bash",
                "-lc",
                "source \"$HOME/miniconda3/etc/profile.d/conda.sh\" && "
                "conda activate allgaits-isaaclab-py311 && python -c " + shlex.quote(PROBE),
            ],
            cwd=REPO_ROOT,
        ),
        _run(
            "isaaclab_sh_p",
            [
                "bash",
                "-lc",
                "source \"$HOME/miniconda3/etc/profile.d/conda.sh\" && "
                "conda activate allgaits-isaaclab-py311 && "
                "./isaaclab.sh -p -c " + shlex.quote(PROBE),
            ],
            cwd=ISAACLAB_ROOT,
            timeout=180,
        ),
    ]
    by_name = {item["name"]: item for item in entrypoints}
    system_ok = bool(by_name["system_python"]["passed"])
    conda_ok = bool(by_name["conda_python"]["passed"])
    wrapper_ok = bool(by_name["isaaclab_sh_p"]["passed"])
    if wrapper_ok and not conda_ok:
        classification = "wrapper_path_issue"
    elif not wrapper_ok and not conda_ok and not system_ok:
        classification = "pxr_unavailable_all_entrypoints"
    elif conda_ok:
        classification = "direct_conda_pxr_available"
    else:
        classification = "mixed"
    payload = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed" if wrapper_ok or conda_ok else "failed",
        "classification": classification,
        "entrypoints": entrypoints,
        "training_loop_run": False,
        "optimizer_run": False,
        "ppo_update_run": False,
        "checkpoint_created": False,
    }
    (REPORT_DIR / "pxr_import_entrypoints.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    (REPORT_DIR / "pxr_import_entrypoints.md").write_text(_markdown(payload), encoding="utf-8")
    (LOG_DIR / "pxr_import_entrypoints.jsonl").write_text(
        "\n".join(json.dumps(item, sort_keys=True) for item in entrypoints) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(payload, indent=2), flush=True)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
