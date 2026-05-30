from pathlib import Path

from allgaits.paths import (
    get_obsidian_vault_dir,
    get_repo_root,
    get_workspace_root,
    timestamped_run_dir,
    workspace_subdir,
)


def test_default_paths_are_absolute():
    assert get_repo_root().is_absolute()
    assert get_workspace_root().is_absolute()
    assert get_obsidian_vault_dir().is_absolute()


def test_workspace_subdir_creates_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    path = workspace_subdir("results/test_paths")
    assert path == tmp_path / "results" / "test_paths"
    assert path.is_dir()


def test_timestamped_run_dir_uses_runs(tmp_path, monkeypatch):
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    path = timestamped_run_dir("smoke cpg")
    assert path.parent == tmp_path / "runs"
    assert path.is_dir()
    assert "smoke_cpg" in path.name
