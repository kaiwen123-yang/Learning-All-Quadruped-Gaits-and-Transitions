from allgaits.isaaclab_port.trainer_env.rsl_rl_config import (
    RSL_RL_SMOKE_CONFIG_METADATA,
    build_rsl_rl_config_payload,
)


def test_rsl_rl_config_metadata_is_smoke_only():
    payload = build_rsl_rl_config_payload()
    assert payload["task_id"] == "AllGaits-Go2-RL-Smoke-v0"
    assert payload["backend"] == "rsl_rl"
    assert payload["action_dim"] == 8
    assert payload["observation_dim"] == 48
    assert payload["max_iterations"] == 1
    assert payload["device"] == "cpu"
    assert payload["resume"] is False
    assert payload["obs_groups"] == {"policy": ["policy"], "critic": ["policy"]}
    assert payload["no_training_this_round"] is True
    assert payload["no_ppo_update_this_round"] is True
    assert payload["no_checkpoint_this_round"] is True
    assert RSL_RL_SMOKE_CONFIG_METADATA.performance_claim is False
    assert RSL_RL_SMOKE_CONFIG_METADATA.paper_result_claim is False

