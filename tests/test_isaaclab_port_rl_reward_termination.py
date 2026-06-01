import numpy as np

from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model_from_string
from allgaits.isaaclab_port.rl_observation import build_smoke_observation
from allgaits.isaaclab_port.rl_reward import REWARD_BOUNDARY, compute_smoke_reward
from allgaits.isaaclab_port.rl_termination import check_smoke_termination
from allgaits.isaaclab_port.safety_limits import joint_limits_by_name, nominal_pose_control_order
from allgaits.isaaclab_port.joint_order import GO2_CONTROL_JOINT_ORDER

from go2_kinematics_fixture import minimal_go2_urdf


def _limits():
    model = load_go2_kinematic_model_from_string(minimal_go2_urdf())
    by_name = joint_limits_by_name(model)
    lower = [by_name[name].lower for name in GO2_CONTROL_JOINT_ORDER]
    upper = [by_name[name].upper for name in GO2_CONTROL_JOINT_ORDER]
    return lower, upper


def test_observation_and_reward_are_finite_for_dummy_smoke_state():
    action = [1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]
    q = list(nominal_pose_control_order())
    dq = [0.0] * 12
    obs = build_smoke_observation(q=q, dq=dq, last_action=action, gait_id=2.0)
    assert obs.shape == (48,)
    assert np.all(np.isfinite(obs))
    lower, upper = _limits()
    reward = compute_smoke_reward(
        action=action,
        q_actual=q,
        q_cmd=q,
        joint_lower=lower,
        joint_upper=upper,
        step_count=1,
        previous_step_count=0,
        reset_success=True,
        command_applied=True,
    )
    assert reward.reward_finite is True
    assert reward.reward_valid is True
    assert set(reward.components) == {"alive", "progress", "action_regularization", "command_safety", "joint_limit"}
    assert "not the AllGaits paper reward" in REWARD_BOUNDARY


def test_termination_checks_horizon_nan_joint_limit_and_failures():
    action = [1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]
    q = list(nominal_pose_control_order())
    dq = [0.0] * 12
    lower, upper = _limits()
    ok = check_smoke_termination(
        step_count=1,
        max_episode_steps=20,
        action=action,
        q_actual=q,
        dq_actual=dq,
        q_cmd=q,
        reward=0.01,
        joint_lower=lower,
        joint_upper=upper,
    )
    assert ok.terminated is False
    assert ok.truncated is False

    truncated = check_smoke_termination(
        step_count=20,
        max_episode_steps=20,
        action=action,
        q_actual=q,
        dq_actual=dq,
        q_cmd=q,
        reward=0.01,
        joint_lower=lower,
        joint_upper=upper,
    )
    assert truncated.truncated is True

    bad_q = list(q)
    bad_q[0] = upper[0]
    limited = check_smoke_termination(
        step_count=1,
        max_episode_steps=20,
        action=action,
        q_actual=bad_q,
        dq_actual=dq,
        q_cmd=q,
        reward=0.01,
        joint_lower=lower,
        joint_upper=upper,
    )
    assert limited.terminated is True
    assert "joint_limit_violation" in limited.reasons

    failed = check_smoke_termination(
        step_count=1,
        max_episode_steps=20,
        action=action,
        q_actual=q,
        dq_actual=dq,
        q_cmd=q,
        reward=0.01,
        joint_lower=lower,
        joint_upper=upper,
        command_path_failed=True,
        asset_reset_failed=True,
    )
    assert {"command_path_failure", "asset_reset_failure"}.issubset(set(failed.reasons))
