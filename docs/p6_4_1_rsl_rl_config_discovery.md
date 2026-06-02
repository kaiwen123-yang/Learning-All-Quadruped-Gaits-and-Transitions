# P6.4.1 RSL-RL Config Discovery

Status on 2026-06-02: `failed_config_entry_point_import_missing_warp`.

The P6.4.1 source tree includes an RSL-RL runner config skeleton:

- entry point: `allgaits.isaaclab_port.trainer_env.allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg`
- backend: `rsl_rl`
- device: `cpu`
- `max_iterations = 1`
- `num_steps_per_env = 8`
- `save_interval = 1000000`
- `obs_groups = {"policy": ["policy"], "critic": ["policy"]}`
- `resume = False`

Runtime resume results:

- WSL command execution: restored.
- `rsl_rl`: importable.
- `rsl-rl-lib`: `3.1.2`.
- `isaaclab_rl`: importable.
- Isaac Lab RSL-RL `train.py`: present.
- Gymnasium registration for `AllGaits-Go2-RL-Smoke-v0`: available.
- Env cfg entry point: registered but not importable.
- Agent cfg entry point: registered but not importable.

Failure details:

- `env_cfg_import_failed:ModuleNotFoundError:No module named 'warp'`
- `agent_cfg_import_failed:ModuleNotFoundError:No module named 'warp'`

Because entry point imports failed, the smoke could not validate `num_envs <= 1`, `max_iterations <= 1`, `device=cpu`, or observation groups from instantiated cfg objects. The metadata fallback still records the intended no-training hard limits, but this does not satisfy the runtime discovery gate.

The discovery script `scripts/test_rsl_rl_config_discovery_smoke.py` is intentionally no-training. It did not call `train.py`, instantiate `OnPolicyRunner`, call `runner.learn`, create checkpoints, run PPO, or train.

Workspace evidence:

- `reports/p6_4_1/rsl_rl_config_discovery_smoke.json`
- `reports/p6_4_1/rsl_rl_config_discovery_smoke.md`
- `logs/p6_4_1_resume/rsl_rl_config_discovery_smoke_resume.log`

Next gate: fix RSL-RL config compatibility for the missing `warp` import path. Do not repair packages or install `warp-lang` without separate explicit approval.
