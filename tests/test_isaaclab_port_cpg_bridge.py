from allgaits.gaits import gait_names
from allgaits.isaaclab_port.cpg_bridge import run_cpg_dryrun, validate_bridge_static_contract


def test_cpg_bridge_runs_all_gaits_without_isaac_runtime():
    validate_bridge_static_contract()
    for gait_name in gait_names():
        summary = run_cpg_dryrun(gait_name, seconds=0.005)
        assert summary.gait_name == gait_name
        assert summary.foot_trajectory_shape == (6, 4, 2)
        assert summary.leg_mapping == {"FR": "FR", "FL": "FL", "HR": "RR", "HL": "RL"}
        assert summary.sends_joint_commands is False
        assert summary.imports_isaac_runtime is False


def test_cpg_bridge_rejects_unknown_gait():
    try:
        run_cpg_dryrun("not_a_gait")
    except ValueError as exc:
        assert "unknown gait" in str(exc)
    else:
        raise AssertionError("expected unknown gait failure")
