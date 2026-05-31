from __future__ import annotations

from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
CHILD = REPO_ROOT / "scripts/run_allgaits_go2_commanded_step_child.py"
PARENT = REPO_ROOT / "scripts/run_allgaits_go2_commanded_step_parent.py"
PLANNER = REPO_ROOT / "scripts/plan_allgaits_go2_commanded_targets.py"


def test_p6_3_commanded_scripts_exist() -> None:
    assert CHILD.exists()
    assert PARENT.exists()
    assert PLANNER.exists()


def test_child_declares_modes_and_cpu_only_runtime() -> None:
    text = CHILD.read_text(encoding="utf-8")
    for mode in ("neutral_hold", "tiny_perturbation", "commanded_single_gait", "commanded_all_gaits_snapshot"):
        assert mode in text
    assert 'device="cpu"' in text
    assert "set_joint_position_target" in text
    assert "write_data_to_sim" in text
    assert "child_json_written_before_close" in text
    assert "torque_control" in text
    assert "real_robot_control" in text
    assert "training_run" in text


def test_parent_uses_process_group_cleanup_and_timeout() -> None:
    text = PARENT.read_text(encoding="utf-8")
    assert "start_new_session=True" in text
    assert "os.killpg" in text
    assert "timeout-sec" in text
    assert "leftover_process_absent" in text
    assert "run_allgaits_go2_commanded_step_child.py" in text


def test_planner_applies_runtime_blend_limit_without_isaac() -> None:
    text = PLANNER.read_text(encoding="utf-8")
    assert "max_runtime_delta" in text
    assert "q_cmd = q_neutral + alpha" in text
    assert "imports_isaac_runtime" in text
    assert "False" in text
