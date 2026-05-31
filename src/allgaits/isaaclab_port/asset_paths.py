"""Asset path helpers for the Isaac Lab Go2 engineering port."""

from __future__ import annotations

import os
from pathlib import Path

from allgaits.paths import get_workspace_root, workspace_subdir


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    return Path(value).expanduser() if value else default


def get_normalized_go2_urdf() -> Path:
    default = get_workspace_root() / "external/assets/go2_urdf/normalized/go2_description_normalized.urdf"
    return _env_path("NORMALIZED_GO2_URDF", default)


def get_go2_usd_path() -> Path:
    default = get_workspace_root() / "external/assets/go2_urdf/usd/go2_description_normalized_imported.usd"
    return _env_path("GO2_USD_PATH", default)


def get_asset_smoke_results_dir() -> Path:
    value = os.environ.get("GO2_ASSET_SMOKE_RESULTS_DIR")
    return Path(value).expanduser() if value else workspace_subdir("reports/p5_p6")


def get_training_smoke_root() -> Path:
    value = os.environ.get("TRAINING_SMOKE_ROOT")
    return Path(value).expanduser() if value else workspace_subdir("runs/training_smoke")
