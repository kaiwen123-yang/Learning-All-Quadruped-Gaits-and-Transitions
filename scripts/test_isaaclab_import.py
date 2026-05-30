#!/usr/bin/env python3
"""Record an Isaac Lab import probe for the isolated port environment."""

from __future__ import annotations

from datetime import datetime
import importlib
import json
from pathlib import Path
import platform
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import workspace_subdir  # noqa: E402


MODULES = ["torch", "isaacsim", "isaaclab", "omni"]


def probe_imports() -> dict[str, object]:
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "sys_executable": sys.executable,
        "python_version": platform.python_version(),
        "modules": {},
    }
    for name in MODULES:
        try:
            module = importlib.import_module(name)
            payload["modules"][name] = {
                "ok": True,
                "version": getattr(module, "__version__", None),
                "file": getattr(module, "__file__", None),
            }
        except Exception as exc:
            payload["modules"][name] = {"ok": False, "error": repr(exc)}

    torch_info: dict[str, object] = {}
    try:
        import torch

        torch_info["version"] = torch.__version__
        torch_info["cuda_version"] = torch.version.cuda
        torch_info["cuda_is_available"] = bool(torch.cuda.is_available())
        if torch.cuda.is_available():
            torch_info["device_name"] = torch.cuda.get_device_name(0)
            torch_info["device_capability"] = list(torch.cuda.get_device_capability(0))
    except Exception as exc:
        torch_info["error"] = repr(exc)
    payload["torch"] = torch_info
    payload["status"] = "passed" if payload["modules"].get("isaaclab", {}).get("ok") else "failed"
    payload["failure_type"] = None if payload["status"] == "passed" else "isaaclab_import_failed"
    return payload


def main() -> int:
    payload = probe_imports()
    json_path = workspace_subdir("reports") / "isaaclab_import_test.json"
    log_path = workspace_subdir("logs") / "isaaclab_import_test.log"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    lines = [
        f"generated={payload['generated']}",
        f"sys_executable={payload['sys_executable']}",
        f"python_version={payload['python_version']}",
        f"status={payload['status']}",
        f"failure_type={payload['failure_type']}",
        f"torch={payload.get('torch')}",
        f"modules={payload.get('modules')}",
    ]
    log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
