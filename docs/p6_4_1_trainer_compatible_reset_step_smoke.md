# P6.4.1 Trainer Compatible Reset Step Smoke

Status on 2026-06-02: `skipped_rsl_rl_config_discovery_failed`.

Scripts added earlier:

- `scripts/run_trainer_compatible_env_smoke_child.py`
- `scripts/run_trainer_compatible_env_smoke_parent.py`

The intended runtime smoke:

- launches through `isaaclab.sh`
- uses AppLauncher
- enforces `SimulationCfg(device="cpu")`
- registers `AllGaits-Go2-RL-Smoke-v0`
- instantiates the DirectRLEnv task
- resets the env
- steps a fixed trot action `[1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]`
- runs at most 20 steps
- writes JSON before close
- uses parent/child timeout cleanup

Runtime resume result:

- Attempted: `false`.
- Reason: RSL-RL config discovery failed first.
- Blocking failure: env cfg and agent cfg entry point imports raised `ModuleNotFoundError: No module named 'warp'`.
- Child process started: `false`.
- Step count completed: `0`.
- Observation finite: not evaluated.
- Reward finite: not evaluated.
- Termination checked: not evaluated.
- Cleanup status: `not_started_no_child_process`.

No training, optimizer, PPO update, checkpoint, video, or real robot control was run.

Workspace evidence:

- `reports/p6_4_1/trainer_compatible_env_smoke_result.json`
- `logs/p6_4_1_resume/rsl_rl_config_discovery_smoke_resume.log`

Next gate: do not run this reset/step smoke again until RSL-RL config discovery is fixed or a later report explicitly justifies why reset/step no longer depends on that discovery gate.
