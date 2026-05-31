from pathlib import Path

from allgaits.isaaclab_port.asset_paths import (
    get_asset_smoke_results_dir,
    get_go2_usd_path,
    get_normalized_go2_urdf,
    get_training_smoke_root,
)


def test_asset_paths_are_env_configurable(monkeypatch, tmp_path):
    urdf = tmp_path / "go2.urdf"
    usd = tmp_path / "go2.usd"
    results = tmp_path / "reports"
    runs = tmp_path / "runs"
    monkeypatch.setenv("NORMALIZED_GO2_URDF", str(urdf))
    monkeypatch.setenv("GO2_USD_PATH", str(usd))
    monkeypatch.setenv("GO2_ASSET_SMOKE_RESULTS_DIR", str(results))
    monkeypatch.setenv("TRAINING_SMOKE_ROOT", str(runs))
    assert get_normalized_go2_urdf() == urdf
    assert get_go2_usd_path() == usd
    assert get_asset_smoke_results_dir() == results
    assert get_training_smoke_root() == runs


def test_asset_paths_default_to_workspace(monkeypatch, tmp_path):
    monkeypatch.delenv("NORMALIZED_GO2_URDF", raising=False)
    monkeypatch.delenv("GO2_USD_PATH", raising=False)
    monkeypatch.setenv("ALLGAITS_WORKSPACE_ROOT", str(tmp_path))
    assert get_normalized_go2_urdf() == Path(tmp_path, "external/assets/go2_urdf/normalized/go2_description_normalized.urdf")
    assert get_go2_usd_path() == Path(tmp_path, "external/assets/go2_urdf/usd/go2_description_normalized_imported.usd")
