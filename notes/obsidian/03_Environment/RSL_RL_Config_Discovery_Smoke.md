---
title: RSL-RL Config Discovery Smoke
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - p6_4_2
  - p6_4_3
  - rsl_rl
  - isaaclab
  - blocker
source: LONGRUN_P6_4_3_PXR_IMPORT_PATH_AND_RSL_RL_ENTRYPOINT_COMPATIBILITY_SAFE
status: failed_missing_pxr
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

## P6.4.3 Update

P6.4.3 reproduced missing `pxr` under system Python, direct conda Python, and `isaaclab.sh -p`.

Current status:
- env cfg import: `ModuleNotFoundError: No module named 'pxr'`
- agent cfg import: `ModuleNotFoundError: No module named 'pxr'`
- runner cfg result: not imported
- safe pxr install allowed: false
- fix path: blocked
- training loop: not run
- optimizer: not run
- PPO update: not run
- checkpoint: not created

Related: [[PXR_Dependency_Metadata_Audit]], [[IsaacLab_Wrapper_Python_Path]], [[P6_4_3_PXR_Import_RSL_RL_Entrypoint_Gate]].
