from pathlib import Path

from allgaits.isaaclab_port.go2_asset_config import GO2_ASSET_CONFIG


def test_go2_asset_config_uses_env_configurable_paths(monkeypatch, tmp_path):
    usd = tmp_path / "go2.usd"
    urdf = tmp_path / "go2.urdf"
    monkeypatch.setenv("GO2_USD_PATH", str(usd))
    monkeypatch.setenv("NORMALIZED_GO2_URDF", str(urdf))
    payload = GO2_ASSET_CONFIG.to_dict()
    assert payload["prim_path"] == "/World/Go2"
    assert Path(payload["usd_path"]) == usd
    assert Path(payload["normalized_urdf_path"]) == urdf
