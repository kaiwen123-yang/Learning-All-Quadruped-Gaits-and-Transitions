# P6.4.1 RSL-RL Config Discovery

Status after P6.4.3 on 2026-06-02: `failed_missing_pxr_provider_not_metadata_confirmed`.

The P6.4.1 source tree includes an RSL-RL runner config skeleton:

- entry point: `allgaits.isaaclab_port.trainer_env.allgaits_go2_agent_cfg:AllGaitsGo2PPORunnerCfg`
- backend: `rsl_rl`
- device: `cpu`
- `max_iterations = 1`
- `num_steps_per_env = 8`
- `save_interval = 1000000`
- `obs_groups = {"policy": ["policy"], "critic": ["policy"]}`
- `resume = False`

P6.4.2 fixed the previous missing `warp` blocker:

- `warp` missing reproduced: yes.
- Local metadata provider: `warp-lang`.
- Installed `warp-lang==1.14.0` in `allgaits-isaaclab-py311` only.
- `import warp`: passed after install.

RSL-RL config discovery after the warp fix:

- `rsl_rl`: importable.
- `rsl-rl-lib`: `3.1.2`.
- `isaaclab_rl`: importable.
- Isaac Lab RSL-RL `train.py`: present.
- Gymnasium registration for `AllGaits-Go2-RL-Smoke-v0`: available.
- Env cfg entry point: failed on `ModuleNotFoundError: No module named 'pxr'`.
- Agent cfg entry point: failed on `ModuleNotFoundError: No module named 'pxr'`.
- Training loop run: `false`.
- Optimizer run: `false`.
- PPO update run: `false`.
- Checkpoint created: `false`.

P6.4.3 pxr audit:

- system Python `pxr.Usd` / `pxr.UsdGeom`: failed.
- direct conda Python `pxr.Usd` / `pxr.UsdGeom`: failed.
- `isaaclab.sh -p` import-only `pxr.Usd` / `pxr.UsdGeom`: failed.
- Local metadata-confirmed pxr provider/package/constraint: none.
- Safe install allowed: `false`.
- Fix path used: `blocked`.
- After-fix discovery rerun: skipped because no safe fix path existed.

Because entry point imports still fail, the smoke cannot validate instantiated `num_envs`, `device`, `max_iterations`, or obs groups from live cfg objects. The metadata fallback remains no-training evidence only; it does not satisfy the runtime discovery gate.

Workspace evidence:

- `reports/p6_4_1/rsl_rl_config_discovery_smoke.json`
- `reports/p6_4_1/rsl_rl_config_discovery_smoke.md`
- `reports/p6_4_2/rsl_rl_config_discovery_after_warp_fix.md`
- `reports/p6_4_2/rsl_rl_config_discovery_after_warp_fix_traceback.md`
- `logs/p6_4_2/rsl_rl_config_discovery_after_warp_fix.log`

Next gate: investigate local Isaac Sim pxr provider or AppLauncher bootstrap path. Do not install or repair `pxr` providers without a separate metadata-confirmed decision gate.

## P6.4.4 Megarun Update

Status after P6.4.4: `passed_applauncher_bootstrap`.

The local Isaac Sim extension cache was confirmed as the `pxr` provider, and
AppLauncher bootstrap made `pxr`, `Usd`, `UsdGeom`, `UsdPhysics`, and
`PhysxSchema` importable. No `pxr`, `usd-core`, or `openusd` package was
installed.

The bootstrap discovery wrapper loaded the real env cfg and agent cfg entry
points after AppLauncher and validated `num_envs=1`, `device=cpu`,
`max_iterations=1`, and valid RSL-RL observation groups.

No `gym.make`, runner creation, optimizer, PPO update, training loop, checkpoint,
or video occurred during config discovery.
