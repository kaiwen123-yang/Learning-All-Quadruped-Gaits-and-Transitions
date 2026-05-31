from allgaits.isaaclab_port.task_config import TASK_CONFIG, TASK_ID


def test_task_config_marks_command_path_and_training_blocked():
    assert TASK_ID == "AllGaits-Go2-Smoke-v0"
    payload = TASK_CONFIG.to_dict()
    assert payload["command_path_ready"] is False
    assert payload["training_allowed"] is False
    assert payload["reset_step_smoke_allowed"] is False
    assert "IK/PD" in payload["reason"]
