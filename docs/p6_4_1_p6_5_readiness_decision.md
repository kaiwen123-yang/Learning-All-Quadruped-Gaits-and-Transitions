# P6.5 Readiness Decision

- generated: `2026-06-02T13:30:50`
- decision: `not_ready`
- next_gate: `local_isaac_sim_pxr_provider_or_app_bootstrap_path_investigation`

| Field | Value |
|---|---:|
| official_training_stack_smoke_passed | `True` |
| rsl_rl_available | `True` |
| warp_available | `True` |
| pxr_available | `False` |
| pxr_fix_path | `blocked` |
| trainer_compatible_env_static_passed | `True` |
| rsl_rl_config_discovery_passed | `False` |
| trainer_compatible_env_runtime_step_passed | `False` |
| CPU_only_policy_satisfied | `True` |
| parent_child_policy_satisfied | `True` |
| no_optimizer_run | `True` |
| no_ppo_update_run | `True` |
| no_checkpoint_created | `True` |
| safety_blocker_present | `True` |
| p6_5_small_controlled_training_ready | `False` |
| required_user_approval | `True` |

`warp-lang==1.14.0` was installed in `allgaits-isaaclab-py311` during P6.4.2 after a metadata-confirmed decision report, and `import warp` now passes. P6.4.3 reproduced missing `pxr` under system Python, direct conda Python, and `isaaclab.sh -p`; local metadata did not confirm a safe standalone pxr/USD provider, so no pxr package was installed. RSL-RL config discovery still fails because env cfg and agent cfg entry point imports raise `ModuleNotFoundError: No module named 'pxr'`.

P6.5 is not authorized in this run. This run did not train, did not run PPO, did not run micro-training, and did not create a checkpoint.
