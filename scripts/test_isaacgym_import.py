#!/usr/bin/env python3
"""Validate that Isaac Gym imports in the isolated Python environment.

The script records interpreter, PyTorch, CUDA, and NVIDIA-SMI metadata. It does
not create a viewer, create a simulator, run reinforcement learning, or train.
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
    except Exception as exc:  # pragma: no cover - depends on host tools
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

    report_path = reports / "isaacgym_import_test.json"
    log_path = logs / "isaacgym_import_test.log"

    result: dict[str, Any] = {
        "status": "unknown",
        "sys_executable": sys.executable,
        "python_version": sys.version,
        "python_version_info": list(sys.version_info[:3]),
        "platform": platform.platform(),
        "workspace_root": str(root),
        "isaacgym_imported": False,
        "isaacgym_gymapi_imported": False,
        "torch_imported": False,
        "torch_version": None,
        "torch_cuda_is_available": None,
        "torch_cuda_version": None,
        "torch_device_name": None,
        "nvidia_smi": run_command(["nvidia-smi"]),
        "errors": [],
    }

    log_lines = [
        "isaacgym_import_test_start",
        f"sys.executable={sys.executable}",
        f"python_version={sys.version}",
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
        result["torch_cuda_is_available"] = bool(torch.cuda.is_available())
        result["torch_cuda_version"] = torch.version.cuda
        if result["torch_cuda_is_available"]:
            result["torch_device_name"] = torch.cuda.get_device_name(0)
        log_lines.append(f"import torch: ok ({torch.__version__})")
        log_lines.append(f"torch.cuda.is_available={result['torch_cuda_is_available']}")
        log_lines.append(f"torch.version.cuda={result['torch_cuda_version']}")
    except Exception as exc:
        result["errors"].append(
            {
                "stage": "import torch",
                "exception": repr(exc),
                "traceback": traceback.format_exc(),
            }
        )
        log_lines.append(f"import torch: failed: {exc!r}")

    if result["isaacgym_imported"] and result["isaacgym_gymapi_imported"]:
        result["status"] = "pass"
    else:
        result["status"] = "fail"

    report_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    log_lines.append(f"report_path={report_path}")
    log_lines.append(f"log_path={log_path}")
    log_lines.append(f"status={result['status']}")
    log_path.write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
