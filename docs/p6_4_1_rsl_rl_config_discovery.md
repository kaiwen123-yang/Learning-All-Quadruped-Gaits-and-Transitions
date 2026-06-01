# P6.4.1 RSL-RL Config Discovery

The P6.4.1 source tree now includes an RSL-RL runner config skeleton:

- entry point: `allgaits.isaaclab_port.trainer_env.allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg`
- backend: `rsl_rl`
- device: `cpu`
- `max_iterations = 1`
- `num_steps_per_env = 8`
- `save_interval = 1000000`
- `obs_groups = {"policy": ["policy"], "critic": ["policy"]}`
- `resume = False`

The discovery script `scripts/test_rsl_rl_config_discovery_smoke.py` is intentionally no-training. It checks registry/config importability and hard limits, but it does not call `train.py`, instantiate `OnPolicyRunner`, call `runner.learn`, create checkpoints, or run PPO.

Result this run: skipped due to WSL command execution unavailable. Windows Python is not the authoritative `allgaits-isaaclab-py311` environment, so the result was not faked from Windows-side imports.

Continuation check on 2026-06-01: WSL execution still timed out even for `/bin/echo`, so config discovery remains skipped.

Third blocked audit check on 2026-06-01: WSL execution still timed out. RSL-RL config discovery remains blocked because it must run in the WSL conda environment.
