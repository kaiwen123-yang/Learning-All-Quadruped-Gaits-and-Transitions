from pathlib import Path


PARENT = Path("scripts/run_go2_asset_reset_step_parent.py")
CHILD = Path("scripts/run_go2_asset_reset_step_child.py")


def test_go2_asset_reset_step_parent_uses_process_group_cleanup():
    text = PARENT.read_text(encoding="utf-8")
    assert "start_new_session=True" in text
    assert "os.killpg(os.getpgid(proc.pid), signal.SIGTERM)" in text
    assert "run_go2_asset_reset_step_child.py" in text
    assert "go2_asset_reset_step_passed_controlled_termination" in text


def test_go2_asset_reset_step_child_is_cpu_only_and_bounded():
    text = CHILD.read_text(encoding="utf-8")
    assert 'SimulationCfg(dt=args.dt, device="cpu")' in text
    assert "args.num_steps = max(0, min(args.num_steps, 5))" in text
    assert "training_run" in text
    assert "control_action_sent" in text
    assert "simulation_app.close()" in text
