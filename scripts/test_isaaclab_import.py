#!/usr/bin/env python3
"""Record an Isaac Lab import probe for the isolated port environment."""

from __future__ import annotations

from datetime import datetime
import importlib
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


MODULES = ["torch", "isaacsim", "isaaclab", "omni"]
REQUIRED_MODULES = ["isaacsim", "isaaclab"]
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
    canonical_env = os.environ.get("CANONICAL_WORKSPACE_ROOT")
    return {
        "workspace_root": str(workspace),
        "workspace_root_is_ascii": all(ord(ch) < 128 for ch in str(workspace)),
        "workspace_root_exists": workspace.exists(),
        "workspace_root_is_symlink": workspace.is_symlink(),
        "workspace_root_resolved": str(resolved),
        "canonical_workspace_root": canonical_env or str(resolved),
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


def _add_isaaclab_source_paths() -> dict[str, object]:
    workspace = get_workspace_root()
    isaaclab_root = Path(os.environ.get("ISAACLAB_ROOT", workspace / "external" / "IsaacLab"))
    source_root = isaaclab_root / "source"
    added: list[str] = []
    for child in [
        "isaaclab",
        "isaaclab_assets",
        "isaaclab_contrib",
        "isaaclab_mimic",
        "isaaclab_rl",
        "isaaclab_tasks",
    ]:
        candidate = source_root / child
        if candidate.exists() and str(candidate) not in sys.path:
            sys.path.insert(0, str(candidate))
            added.append(str(candidate))
    return {
        "isaaclab_root": str(isaaclab_root),
        "isaaclab_root_exists": isaaclab_root.exists(),
        "source_paths_added": added,
    }


def _classify_failure(modules: dict[str, dict[str, object]]) -> str | None:
    if all(modules.get(name, {}).get("ok") for name in REQUIRED_MODULES):
        return None
    joined_errors = "\n".join(
        str(value.get("error", "")) + "\n" + str(value.get("traceback", ""))
        for value in modules.values()
        if not value.get("ok")
    ).lower()
    if "eula" in joined_errors or "license agreement" in joined_errors or "omniverse" in joined_errors:
        return "eula_env_not_respected"
    if not modules.get("isaacsim", {}).get("ok"):
        return "isaacsim_import_failed_after_eula"
    if not modules.get("isaaclab", {}).get("ok"):
        return "isaaclab_import_failed_after_eula"
    return "unknown_import_failure"


def probe_imports() -> dict[str, object]:
    path_info = _path_encoding_guard()
    eula_info = _eula_gate()
    source_info = _add_isaaclab_source_paths()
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
        "eula_gate": eula_info,
        "path_encoding_guard": path_info,
        "isaaclab_source_context": source_info,
        "modules": {},
    }
    modules: dict[str, dict[str, object]] = {}
    for name in MODULES:
        try:
            module = importlib.import_module(name)
            modules[name] = {
                "ok": True,
                "version": getattr(module, "__version__", None),
                "file": getattr(module, "__file__", None),
            }
        except Exception as exc:
            modules[name] = {"ok": False, "error": repr(exc), "traceback": traceback.format_exc()}
    payload["modules"] = modules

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
    payload["status"] = "passed" if all(modules.get(name, {}).get("ok") for name in REQUIRED_MODULES) else "failed"
    payload["failure_type"] = _classify_failure(modules)
    return payload


def _write_outputs(payload: dict[str, object]) -> None:
    report_dir = workspace_subdir("reports")
    log_dir = workspace_subdir("logs")
    json_text = json.dumps(payload, indent=2, ensure_ascii=False)
    for name in ["isaaclab_import_test_eula_accepted.json", "isaaclab_import_test_24g.json"]:
        (report_dir / name).write_text(json_text + "\n", encoding="utf-8")
    lines = [
        f"generated={payload['generated']}",
        f"sys_executable={payload['sys_executable']}",
        f"python_version={payload['python_version']}",
        f"memory_visible_gib={payload['memory_visible_gib']}",
        f"swap_visible_gib={payload['swap_visible_gib']}",
        f"memory_below_official_recommended={payload['memory_below_official_recommended']}",
        f"training_allowed={payload['training_allowed']}",
        f"viewer_allowed={payload['viewer_allowed']}",
        f"real_robot_control_allowed={payload['real_robot_control_allowed']}",
        f"eula_gate={payload['eula_gate']}",
        f"path_encoding_guard={payload['path_encoding_guard']}",
        f"isaaclab_source_context={payload['isaaclab_source_context']}",
        f"status={payload['status']}",
        f"failure_type={payload['failure_type']}",
        f"torch={payload.get('torch')}",
        f"modules={payload.get('modules')}",
    ]
    for name in ["isaaclab_import_test_eula_accepted.log", "isaaclab_import_test_24g.log"]:
        (log_dir / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)


def main() -> int:
    payload = probe_imports()
    _write_outputs(payload)
    return 0 if payload["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
