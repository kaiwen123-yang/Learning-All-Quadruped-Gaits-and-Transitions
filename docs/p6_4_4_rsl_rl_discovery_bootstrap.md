# P6.4.4 RSL-RL Discovery Bootstrap

Status: `passed_applauncher_bootstrap`.

Full Isaac Lab `scripts/reinforcement_learning/rsl_rl/train.py` is not safe for
config discovery because it proceeds from config loading to `gym.make`, runner
creation, config dumps, and `runner.learn()`.

The safe wrapper path is:

1. start AppLauncher in a child process;
2. register `AllGaits-Go2-RL-Smoke-v0`;
3. call Isaac Lab's registry config loader for `env_cfg_entry_point` and
   `rsl_rl_cfg_entry_point`;
4. validate `num_envs=1`, `device=cpu`, `max_iterations=1`, and observation
   groups;
5. write JSON before close and exit without env instantiation or training.

Result:

- `rsl_rl_importable=true`, `rsl-rl-lib==3.1.2`.
- env cfg class: `AllGaitsGo2DirectEnvCfg`.
- agent cfg class: `AllGaitsGo2PPORunnerCfg`.
- `num_envs_hard_limit_ok=true`.
- `max_iterations_hard_limit_ok=true`.
- `device_cpu=true`.
- `obs_groups_valid=true`.

No optimizer, PPO update, runner, checkpoint, video, or real robot control was
run during discovery.
