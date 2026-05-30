#!/usr/bin/env python3
"""Validate Isaac Gym import with explicit runtime linker diagnostics.

This script is for the P3.1.1 closure gate. It records LD_LIBRARY_PATH,
libpython presence, Isaac Gym import status, and PyTorch CUDA metadata. It does
not create a viewer, create a simulator, or run training.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import traceback
from typing import Any


DEFAULT_WORKSPACE_ROOT = Path(
    "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions"
)


def workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT", DEFAULT_WORKSPACE_ROOT))


def run_command(command: list[str]) -> dict[str, Any]:
    try:
        completed = subprocess.run(
            command,
            check=False,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=20,
        )
    except Exception as exc:  # pragma: no cover - host dependent
        return {
            "command": command,
            "ok": False,
            "exception": repr(exc),
            "stdout": "",
            "stderr": "",
        }
    return {
        "command": command,
        "ok": completed.returncode == 0,
        "returncode": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }


def main() -> int:
    root = workspace_root()
    reports = root / "reports"
    logs = root / "logs"
    reports.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)

    report_path = reports / "isaacgym_import_ldpath_test.json"
    log_path = logs / "isaacgym_import_ldpath_test.log"

    conda_prefix = os.environ.get("CONDA_PREFIX")
    expected_libpython = (
        Path(conda_prefix) / "lib" / "libpython3.8.so.1.0" if conda_prefix else None
    )

    result: dict[str, Any] = {
        "status": "unknown",
        "sys_executable": sys.executable,
        "python_version": sys.version,
        "python_version_info": list(sys.version_info[:3]),
        "platform": platform.platform(),
        "workspace_root": str(root),
        "conda_prefix": conda_prefix,
        "ld_library_path": os.environ.get("LD_LIBRARY_PATH", ""),
        "ld_preload": os.environ.get("LD_PRELOAD", ""),
        "expected_libpython": str(expected_libpython) if expected_libpython else None,
        "expected_libpython_exists": bool(expected_libpython and expected_libpython.exists()),
        "isaacgym_imported": False,
        "isaacgym_gymapi_imported": False,
        "torch_imported": False,
        "torch_version": None,
        "torch_cuda_version": None,
        "torch_cuda_is_available": None,
        "torch_device_name": None,
        "torch_device_capability": None,
        "nvidia_smi": run_command(["nvidia-smi"]),
        "errors": [],
    }

    log_lines = [
        "isaacgym_import_ldpath_test_start",
        f"sys.executable={sys.executable}",
        f"python_version={sys.version}",
        f"CONDA_PREFIX={conda_prefix}",
        f"LD_LIBRARY_PATH={result['ld_library_path']}",
        f"LD_PRELOAD={result['ld_preload']}",
        f"expected_libpython={result['expected_libpython']}",
        f"expected_libpython_exists={result['expected_libpython_exists']}",
    ]

    try:
        import isaacgym  # noqa: F401

        result["isaacgym_imported"] = True
        log_lines.append("import isaacgym: ok")
    except Exception as exc:
        result["errors"].append(
            {
                "stage": "import isaacgym",
                "exception": repr(exc),
                "traceback": traceback.format_exc(),
            }
        )
        log_lines.append(f"import isaacgym: failed: {exc!r}")

    if result["isaacgym_imported"]:
        try:
            from isaacgym import gymapi  # noqa: F401

            result["isaacgym_gymapi_imported"] = True
            log_lines.append("import isaacgym.gymapi: ok")
        except Exception as exc:
            result["errors"].append(
                {
                    "stage": "import isaacgym.gymapi",
                    "exception": repr(exc),
                    "traceback": traceback.format_exc(),
                }
            )
            log_lines.append(f"import isaacgym.gymapi: failed: {exc!r}")

    try:
        import torch

        result["torch_imported"] = True
        result["torch_version"] = torch.__version__
        result["torch_cuda_version"] = torch.version.cuda
        result["torch_cuda_is_available"] = bool(torch.cuda.is_available())
        if result["torch_cuda_is_available"]:
            result["torch_device_name"] = torch.cuda.get_device_name(0)
            result["torch_device_capability"] = list(torch.cuda.get_device_capability(0))
        log_lines.append(f"import torch: ok ({torch.__version__})")
        log_lines.append(f"torch.version.cuda={result['torch_cuda_version']}")
        log_lines.append(f"torch.cuda.is_available={result['torch_cuda_is_available']}")
        log_lines.append(f"torch_device_name={result['torch_device_name']}")
        log_lines.append(f"torch_device_capability={result['torch_device_capability']}")
    except Exception as exc:
        result["errors"].append(
            {
                "stage": "torch metadata",
                "exception": repr(exc),
                "traceback": traceback.format_exc(),
            }
        )
        log_lines.append(f"torch metadata: failed: {exc!r}")

    if result["isaacgym_imported"] and result["isaacgym_gymapi_imported"]:
        result["status"] = "pass"
    else:
        result["status"] = "fail"

    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    log_lines.extend(
        [
            f"report_path={report_path}",
            f"log_path={log_path}",
            f"status={result['status']}",
        ]
    )
    log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
