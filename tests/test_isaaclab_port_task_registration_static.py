from pathlib import Path

from allgaits.isaaclab_port.smoke_env_spec import SMOKE_ENV_SPEC, reset_step_decision
from allgaits.isaaclab_port.task_registration import REGISTRATION_SPEC, registration_payload


def test_registration_spec_is_static_only_and_not_runnable_env():
    payload = registration_payload()
    assert payload["task_id"] == "AllGaits-Go2-Smoke-v0"
    assert payload["static_only"] is True
    assert payload["command_path_ready"] is False
    assert payload["training_allowed"] is False
    assert payload["entry_point"] == "allgaits.isaaclab_port.smoke_env_spec:SMOKE_ENV_SPEC"
    assert REGISTRATION_SPEC.disable_env_checker is True


def test_smoke_env_spec_blocks_runtime_training_and_commands():
    payload = SMOKE_ENV_SPEC.to_dict()
    assert payload["imports_isaac_runtime"] is False
    assert payload["calls_gym_make"] is False
    assert payload["launches_training"] is False
    assert payload["sends_joint_commands"] is False
    assert reset_step_decision()["allgaits_go2_reset_step_smoke"] == "skipped_no_ik_pd_command_path"


def test_registration_smoke_script_static_only_guard():
    text = Path("scripts/test_allgaits_go2_task_registration_smoke.py").read_text(encoding="utf-8")
    assert "runtime-check is blocked" in text
    assert "calls_gym_make" in text
    assert "launches_training" in text
