"""Path helpers for the AllGaits reproduction workspace.

The project deliberately uses two roots:
- REPO_ROOT stores version-controlled code and small documentation.
- WORKSPACE_ROOT stores generated figures, logs, checkpoints, papers, and notes.
"""

from __future__ import annotations

from datetime import datetime
import os
from pathlib import Path
import re


DEFAULT_REPO_ROOT = Path("/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions")
DEFAULT_WORKSPACE_ROOT = Path(
    "/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions"
)

WORKSPACE_DIRS: dict[str, tuple[str, bool, bool]] = {
    "papers": ("Local paper PDFs and reading inputs.", False, True),
    "notes/obsidian": ("Primary Obsidian vault for reproduction knowledge.", False, False),
    "docs_mirror": ("Mirror of repository documentation for Windows-side browsing.", False, False),
    "plans": ("Execution plans and exported planning snapshots.", False, False),
    "figures": ("Generated figures from smoke tests and later experiments.", False, True),
    "artifacts": ("Generated artifacts that are too large or volatile for Git.", False, True),
    "runs": ("Training or smoke-test run directories.", False, True),
    "results": ("Structured numerical results and compact exports.", False, True),
    "logs": ("Environment, sync, smoke-test, and training logs.", False, True),
    "checkpoints": ("Model checkpoints. Never commit.", False, True),
    "videos": ("Rendered robot or diagnostic videos. Never commit.", False, True),
    "external": ("Read-only notes about upstream repositories and dependencies.", False, True),
    "issues": ("Windows-side issue log mirror and exported issue notes.", False, False),
    "reports": ("Generated reports and summaries.", False, True),
    "tmp": ("Temporary files scoped to this project.", False, True),
    "repo_mirror": ("Mirror of selected top-level repository files.", False, False),
}


def _env_path(name: str, default: Path) -> Path:
    value = os.environ.get(name)
    return Path(value).expanduser() if value else default


def get_repo_root() -> Path:
    """Return the version-controlled source root."""

    return _env_path("ALLGAITS_REPO_ROOT", DEFAULT_REPO_ROOT)


def get_workspace_root() -> Path:
    """Return the Windows-backed workspace root for generated outputs."""

    return _env_path("ALLGAITS_WORKSPACE_ROOT", DEFAULT_WORKSPACE_ROOT)


def get_obsidian_vault_dir() -> Path:
    """Return the primary Obsidian vault directory."""

    return _env_path("OBSIDIAN_VAULT_DIR", get_workspace_root() / "notes" / "obsidian")


def readme_text(name: str) -> str:
    """Return the README text for a workspace directory."""

    purpose, tracked, may_contain_large = WORKSPACE_DIRS[name]
    return (
        f"# {name}\n\n"
        f"Purpose: {purpose}\n\n"
        f"Stored in Git: {'yes' if tracked else 'no'}.\n\n"
        f"May contain large files: {'yes' if may_contain_large else 'no'}.\n\n"
        "This directory belongs to WORKSPACE_ROOT, not the source repository. "
        "Generated outputs should be written here through `allgaits.paths` or project scripts.\n"
    )


def ensure_workspace_tree() -> Path:
    """Create the required WORKSPACE_ROOT tree without deleting user files."""

    root = get_workspace_root()
    for name in WORKSPACE_DIRS:
        path = root / name
        path.mkdir(parents=True, exist_ok=True)
        readme = path / "README.md"
        if not readme.exists():
            readme.write_text(readme_text(name), encoding="utf-8")
    get_obsidian_vault_dir().mkdir(parents=True, exist_ok=True)
    return root


def workspace_subdir(name: str) -> Path:
    """Return and create a subdirectory under WORKSPACE_ROOT."""

    clean = name.strip("/\\")
    if not clean:
        raise ValueError("workspace subdirectory name must be non-empty")
    path = get_workspace_root() / clean
    path.mkdir(parents=True, exist_ok=True)
    return path


def timestamped_run_dir(prefix: str) -> Path:
    """Create a timestamped run directory under WORKSPACE_ROOT/runs."""

    safe_prefix = re.sub(r"[^A-Za-z0-9_.-]+", "_", prefix).strip("._") or "run"
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = workspace_subdir("runs") / f"{stamp}_{safe_prefix}"
    path.mkdir(parents=True, exist_ok=False)
    return path
