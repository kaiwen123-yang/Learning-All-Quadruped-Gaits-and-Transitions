#!/usr/bin/env python3
"""Run the minimal CUDA tensor smoke expected for the Isaac Lab port env."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
import platform
import sys
import traceback

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import workspace_subdir  # noqa: E402


def run_smoke() -> dict[str, object]:
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "sys_executable": sys.executable,
        "python_version": platform.python_version(),
        "status": "failed",
        "failure_type": None,
    }
    try:
        import torch

        payload["torch_version"] = torch.__version__
        payload["torch_version_cuda"] = torch.version.cuda
        payload["cuda_is_available"] = bool(torch.cuda.is_available())
        if not torch.cuda.is_available():
            payload["failure_type"] = "torch_cuda_unavailable"
            return payload
        payload["device_name"] = torch.cuda.get_device_name(0)
        payload["device_capability"] = list(torch.cuda.get_device_capability(0))
        result = torch.ones((8,), device="cuda") + 1
        torch.cuda.synchronize()
        payload["result"] = result.detach().cpu().tolist()
        payload["status"] = "passed"
        return payload
    except Exception as exc:
        payload["error"] = repr(exc)
        payload["traceback"] = traceback.format_exc()
        payload["failure_type"] = (
            "torch_blackwell_failed"
            if "no kernel image" in repr(exc).lower() or "sm_120" in repr(exc).lower()
            else "unknown"
        )
        return payload


def main() -> int:
    payload = run_smoke()
    json_path = workspace_subdir("reports") / "isaaclab_torch_cuda_smoke.json"
    log_path = workspace_subdir("logs") / "isaaclab_torch_cuda_smoke.log"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    log_path.write_text("\n".join(f"{key}={value}" for key, value in payload.items()) + "\n", encoding="utf-8")
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
