---
title: RSL-RL Config Discovery Smoke
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - p6_4_2
  - rsl_rl
  - isaaclab
  - blocker
source: LONGRUN_P6_4_2_WARP_IMPORT_AND_RSL_RL_CONFIG_COMPATIBILITY_SAFE
status: failed_after_warp_fix
---

# RSL-RL Config Discovery Smoke

P6.4.2 fixed the previous missing `warp` blocker from this smoke by installing `warp-lang==1.14.0` after local metadata confirmation. `import warp` now passes.

After the fix, the smoke still failed:
- env cfg import: `ModuleNotFoundError: No module named 'pxr'`
- agent cfg import: `ModuleNotFoundError: No module named 'pxr'`
- training loop: not run
- optimizer: not run
- PPO update: not run
- checkpoint: not created

The next gate is a separate RSL-RL entry point compatibility / `pxr` dependency metadata investigation. Do not install a `pxr` provider without a new decision report.

Related: [[Warp_Dependency_Metadata_Audit]], [[Trainer_Compatible_Reset_Step_Smoke]], [[No_Training_Boundary]].
