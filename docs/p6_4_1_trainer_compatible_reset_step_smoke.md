# P6.4.1 Trainer Compatible Reset Step Smoke

Status after P6.4.3 on 2026-06-02: `skipped_rsl_rl_config_discovery_failed_missing_pxr_provider_not_confirmed`.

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

P6.4.2 result:

- Attempted: `false`.
- Reason: RSL-RL config discovery failed after the warp fix.
- Blocking failure: env cfg and agent cfg entry point imports now raise `ModuleNotFoundError: No module named 'pxr'`.
- Child process started: `false`.
- Step count completed: `0`.
- Observation finite: not evaluated.
- Reward finite: not evaluated.
- Termination checked: not evaluated.
- Cleanup status: `not_started_no_child_process`.

P6.4.3 result:

- Attempted: `false`.
- Reason: RSL-RL config discovery remained blocked by missing `pxr`.
- Blocking failure: no direct `pxr.Usd` / `pxr.UsdGeom` visibility in system Python, direct conda Python, or `isaaclab.sh -p`.
- Safe pxr install allowed: `false`.
- Child process started: `false`.
- Step count completed: `0`.
- Observation finite: not evaluated.
- Reward finite: not evaluated.
- Termination checked: not evaluated.
- Cleanup status: `not_started_no_child_process`.

No training, optimizer, PPO update, checkpoint, video, or real robot control was run.

Workspace evidence:

- `reports/p6_4_1/trainer_compatible_env_smoke_result.json`
- `logs/p6_4_2/rsl_rl_config_discovery_after_warp_fix.log`
- `reports/p6_4_2/rsl_rl_config_discovery_after_warp_fix_traceback.md`
- `reports/p6_4_3/pxr_import_entrypoints.md`
- `reports/p6_4_3/pxr_import_dependency_audit.md`

Next gate: do not run this reset/step smoke again until RSL-RL config discovery passes.

## P6.4.4 Megarun Update

Status after P6.4.4: `passed`.

After AppLauncher-bootstrap config discovery passed, the trainer-compatible env
reset/step smoke ran under CPU-only parent/child isolation. It completed 20
steps with finite observation and reward, checked termination, applied the
bounded command path, and left no child process behind.

No optimizer, PPO update, checkpoint, video, performance claim, convergence
claim, gait learning claim, COT claim, paper reproduction claim, or real robot
control occurred in this reset/step gate.
