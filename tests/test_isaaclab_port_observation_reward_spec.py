from allgaits.isaaclab_port.observation_spec import dry_run_observation_names, observation_spec_payload
from allgaits.isaaclab_port.reward_spec import any_reward_implemented, reward_spec_payload


def test_observation_spec_is_metadata_only_with_dryrun_fields():
    names = dry_run_observation_names()
    assert "last_action" in names
    assert "cpg_r" in names
    assert "joint_positions" not in names
    payload = observation_spec_payload()
    assert any(item["name"] == "foot_contact_booleans" for item in payload)


def test_reward_spec_makes_no_implemented_paper_claim():
    assert any_reward_implemented() is False
    payload = reward_spec_payload()
    assert any(item["name"] == "linear_velocity_tracking" for item in payload)
    assert any(item["name"] == "power_penalty" for item in payload)
