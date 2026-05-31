import yaml


def test_isaaclab_go2_allgaits_port_config_boundaries():
    with open("configs/isaaclab_go2_allgaits_port.yaml", encoding="utf-8") as handle:
        payload = yaml.safe_load(handle)
    assert payload["asset"]["prim_path"] == "/World/Go2"
    assert payload["mapping"]["allgaits_to_go2"] == {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}
    assert payload["action"]["dimension"] == 8
    assert payload["action"]["mu_range"] == [1.0, 2.0]
    assert payload["action"]["omega_hz_range"] == [0.0, 8.0]
    assert payload["runtime_policy"]["cpu_only"] is True
    assert payload["runtime_policy"]["training_allowed"] is False
    assert payload["runtime_policy"]["micro_training_allowed_only_with_explicit_gate"] is True
