#!/usr/bin/env python3
"""Run the minimal CUDA tensor smoke expected for the Isaac Lab port env."""

from __future__ import annotations

from datetime import datetime
import json
import os
from pathlib import Path
import platform
import sys
import traceback

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from allgaits.paths import get_workspace_root, workspace_subdir  # noqa: E402


OFFICIAL_RECOMMENDED_RAM_GIB = 32.0


def _memory_visible_gib() -> float | None:
    try:
        for line in Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                return round(int(line.split()[1]) / 1024 / 1024, 2)
    except Exception:
        return None
    return None


def _swap_visible_gib() -> float | None:
    total_kb = 0
    try:
        for line in Path("/proc/swaps").read_text(encoding="utf-8").splitlines()[1:]:
            parts = line.split()
            if len(parts) >= 3:
                total_kb += int(parts[2])
    except Exception:
        return None
    return round(total_kb / 1024 / 1024, 2)


def _path_encoding_guard() -> dict[str, object]:
    workspace = get_workspace_root()
    resolved = workspace.resolve() if workspace.exists() else workspace
    return {
        "workspace_root": str(workspace),
        "workspace_root_is_ascii": all(ord(ch) < 128 for ch in str(workspace)),
        "workspace_root_exists": workspace.exists(),
        "workspace_root_is_symlink": workspace.is_symlink(),
        "workspace_root_resolved": str(resolved),
        "canonical_workspace_root": os.environ.get("CANONICAL_WORKSPACE_ROOT") or str(resolved),
        "uses_ascii_symlink": workspace.is_symlink() and all(ord(ch) < 128 for ch in str(workspace)),
    }


def _eula_gate() -> dict[str, object]:
    value = os.environ.get("OMNI_KIT_ACCEPT_EULA")
    return {
        "user_explicit_eula_acceptance": True,
        "eula_env_var": "OMNI_KIT_ACCEPT_EULA",
        "eula_env_present": value is not None,
        "eula_env_value": value,
        "eula_env_value_accepted": value is not None and value.lower() in {"y", "yes", "1"},
        "persisted_to_shell_profile": False,
    }


def run_smoke() -> dict[str, object]:
    memory_visible_gib = _memory_visible_gib()
    swap_visible_gib = _swap_visible_gib()
    payload: dict[str, object] = {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "sys_executable": sys.executable,
        "python_version": platform.python_version(),
        "memory_visible_gib": memory_visible_gib,
        "swap_visible_gib": swap_visible_gib,
        "memory_below_official_recommended": (
            memory_visible_gib is None or memory_visible_gib < OFFICIAL_RECOMMENDED_RAM_GIB
        ),
        "memory_user_accepted_24g_plus_swap": True,
        "training_allowed": False,
        "viewer_allowed": False,
        "real_robot_control_allowed": False,
        "eula_gate": _eula_gate(),
        "path_encoding_guard": _path_encoding_guard(),
        "smoke_expression": 'torch.ones((8,), device="cuda") + 1',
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
        error_text = repr(exc).lower()
        payload["error"] = repr(exc)
        payload["traceback"] = traceback.format_exc()
        payload["failure_type"] = (
            "torch_blackwell_failed"
            if "no kernel image" in error_text or "sm_120" in error_text
            else "unknown_torch_cuda_failure"
        )
        return payload


def _write_outputs(payload: dict[str, object]) -> None:
    report_dir = workspace_subdir("reports")
    log_dir = workspace_subdir("logs")
    json_text = json.dumps(payload, indent=2, ensure_ascii=False)
    for name in ["isaaclab_torch_cuda_smoke_eula_retry.json", "isaaclab_torch_cuda_smoke_24g.json"]:
        (report_dir / name).write_text(json_text + "\n", encoding="utf-8")
    lines = [f"{key}={value}" for key, value in payload.items()]
    for name in ["isaaclab_torch_cuda_smoke_eula_retry.log", "isaaclab_torch_cuda_smoke_24g.log"]:
        (log_dir / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)


def main() -> int:
    payload = run_smoke()
    _write_outputs(payload)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
