#!/usr/bin/env python3
"""Run the smallest CUDA tensor smoke test for the P3.1.1 gate."""

from __future__ import annotations

import json
import os
from pathlib import Path
import platform
import sys
import traceback
from typing import Any


DEFAULT_WORKSPACE_ROOT = Path(
    "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions"
)


def workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT", DEFAULT_WORKSPACE_ROOT))


def main() -> int:
    root = workspace_root()
    reports = root / "reports"
    logs = root / "logs"
    reports.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    report_path = reports / "torch_cuda_sm120_smoke.json"
    log_path = logs / "torch_cuda_sm120_smoke.log"

    result: dict[str, Any] = {
        "status": "unknown",
        "sys_executable": sys.executable,
        "python_version": sys.version,
        "platform": platform.platform(),
        "conda_prefix": os.environ.get("CONDA_PREFIX"),
        "ld_library_path": os.environ.get("LD_LIBRARY_PATH", ""),
        "torch_imported": False,
        "torch_version": None,
        "torch_cuda_version": None,
        "torch_cuda_is_available": None,
        "torch_device_name": None,
        "torch_device_capability": None,
        "kernel_result": None,
        "errors": [],
    }
    log_lines = [
        "torch_cuda_sm120_smoke_start",
        f"sys.executable={sys.executable}",
        f"python_version={sys.version}",
    ]

    try:
        import torch

        result["torch_imported"] = True
        result["torch_version"] = torch.__version__
        result["torch_cuda_version"] = torch.version.cuda
        result["torch_cuda_is_available"] = bool(torch.cuda.is_available())
        if result["torch_cuda_is_available"]:
            result["torch_device_name"] = torch.cuda.get_device_name(0)
            result["torch_device_capability"] = list(torch.cuda.get_device_capability(0))
            x = torch.ones((8,), device="cuda")
            y = x + 1
            torch.cuda.synchronize()
            result["kernel_result"] = y.cpu().tolist()
            result["status"] = "pass"
        else:
            result["status"] = "fail"
            result["errors"].append(
                {
                    "stage": "cuda availability",
                    "exception": "torch.cuda.is_available() returned False",
                }
            )
        log_lines.append(f"torch_version={result['torch_version']}")
        log_lines.append(f"torch.version.cuda={result['torch_cuda_version']}")
        log_lines.append(f"torch.cuda.is_available={result['torch_cuda_is_available']}")
        log_lines.append(f"torch_device_name={result['torch_device_name']}")
        log_lines.append(f"torch_device_capability={result['torch_device_capability']}")
        log_lines.append(f"kernel_result={result['kernel_result']}")
    except Exception as exc:
        result["status"] = "fail"
        result["errors"].append(
            {
                "stage": "torch cuda smoke",
                "exception": repr(exc),
                "traceback": traceback.format_exc(),
            }
        )
        log_lines.append(f"torch cuda smoke: failed: {exc!r}")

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
