import sys

from allgaits.isaaclab_port.rl_registration import RL_SMOKE_REGISTRATION, build_registration_payload


def test_rl_registration_is_static_metadata_only():
    payload = build_registration_payload()
    assert payload["task_id"] == "AllGaits-Go2-RL-Smoke-v0"
    assert payload["static_only"] is True
    assert payload["imports_isaac_runtime"] is False
    assert payload["launches_training"] is False
    assert payload["action_dim"] == 8
    assert payload["observation_dim"] == 48
    assert RL_SMOKE_REGISTRATION.performance_claim is False
    assert "isaaclab" not in sys.modules
    assert "isaacsim" not in sys.modules
