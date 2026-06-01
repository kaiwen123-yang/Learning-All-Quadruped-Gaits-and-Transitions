import sys

from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC, RL_TASK_ID
from allgaits.isaaclab_port.rl_task_config import RL_SMOKE_TASK_CONFIG


def test_rl_env_spec_is_static_and_claim_safe():
    assert RL_ENV_SPEC.task_id == "AllGaits-Go2-RL-Smoke-v0"
    assert RL_TASK_ID == RL_ENV_SPEC.task_id
    assert RL_ENV_SPEC.action_dim == 8
    assert RL_ENV_SPEC.observation_dim == 48
    assert RL_ENV_SPEC.reward_scope == "smoke_only_not_paper_reward"
    assert RL_ENV_SPEC.strict_reproduction is False
    assert RL_ENV_SPEC.performance_claim is False
    assert RL_ENV_SPEC.gait_learning_claim is False
    assert RL_ENV_SPEC.cot_claim is False
    assert RL_ENV_SPEC.real_robot_control_allowed is False
    assert "isaaclab" not in sys.modules
    assert "isaacsim" not in sys.modules


def test_rl_task_config_keeps_p6_4_limits():
    payload = RL_SMOKE_TASK_CONFIG.to_dict()
    assert payload["task_id"] == RL_ENV_SPEC.task_id
    assert payload["max_num_envs"] == 1
    assert payload["max_iterations"] == 1
    assert payload["max_runtime_delta_rad"] == 0.03
    assert payload["control_to_normalized_urdf_indices"] == (3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8)
    assert payload["real_robot_control_allowed"] is False
