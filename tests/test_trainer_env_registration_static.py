from allgaits.isaaclab_port.trainer_env.registration import (
    TRAINER_ENV_REGISTRATION,
    build_trainer_registration_payload,
)


def test_trainer_registration_metadata_points_to_direct_env():
    payload = build_trainer_registration_payload()
    assert payload["task_id"] == "AllGaits-Go2-RL-Smoke-v0"
    assert payload["recommended_env_type"] == "DirectRLEnv"
    assert payload["trainer_compatible"] is True
    assert payload["entry_point"].endswith("allgaits_go2_direct_env:AllGaitsGo2DirectEnv")
    assert payload["env_cfg_entry_point"].endswith("allgaits_go2_direct_env_cfg:AllGaitsGo2DirectEnvCfg")
    assert payload["rsl_rl_cfg_entry_point"].endswith("allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg")
    assert payload["action_dim"] == 8
    assert payload["observation_dim"] == 48
    assert payload["max_num_envs"] == 1
    assert payload["max_iterations"] == 1
    assert payload["no_checkpoint"] is True
    assert TRAINER_ENV_REGISTRATION.launches_training is False
    assert TRAINER_ENV_REGISTRATION.imports_isaac_runtime_at_package_import is False

