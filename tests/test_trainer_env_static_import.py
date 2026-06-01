import sys


def test_trainer_env_package_import_is_runtime_free():
    import allgaits.isaaclab_port.trainer_env as trainer_env

    assert trainer_env.TRAINER_ENV_REGISTRATION.task_id == "AllGaits-Go2-RL-Smoke-v0"
    assert trainer_env.TRAINER_ENV_REGISTRATION.trainer_compatible is True
    assert trainer_env.RSL_RL_SMOKE_CONFIG_METADATA.max_iterations == 1
    assert "isaaclab" not in sys.modules
    assert "isaacsim" not in sys.modules
    assert "rsl_rl" not in sys.modules

