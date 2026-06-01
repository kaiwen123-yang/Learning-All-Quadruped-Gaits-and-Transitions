# P6.4.1 Trainer Compatible Reset Step Smoke

Scripts added:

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

Result this run: skipped because WSL command execution timed out before conda/Isaac could be run. No child process was started for this smoke. No training, optimizer, PPO update, checkpoint, video, or real robot control was run.

Continuation check on 2026-06-01: WSL execution still timed out even for `/bin/echo`, so the trainer-compatible reset/step smoke remains unrun.

Third blocked audit check on 2026-06-01: WSL execution still timed out. The trainer-compatible reset/step smoke remains blocked because it must run through Isaac Lab in a WSL parent/child process.
