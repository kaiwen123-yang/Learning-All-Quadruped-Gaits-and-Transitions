---
title: Issue 20260602 1246 P6.4.2 RSL-RL Config Discovery Missing PXR
created: 2026-06-02
updated: 2026-06-02
tags: [allgaits, p6_4_2, issue, rsl_rl, isaaclab, pxr]
source: LONGRUN_P6_4_2_WARP_IMPORT_AND_RSL_RL_CONFIG_COMPATIBILITY_SAFE
status: open
---

# Issue 20260602 1246 P6.4.2 RSL-RL Config Discovery Missing PXR

## Symptom

After `warp-lang==1.14.0` was installed and `import warp` passed, RSL-RL config discovery still failed when importing env cfg and agent cfg entry points.

Error:

`ModuleNotFoundError: No module named 'pxr'`

## Evidence

- `reports/p6_4_2/rsl_rl_config_discovery_after_warp_fix_traceback.md`
- `logs/p6_4_2/rsl_rl_config_discovery_after_warp_fix.log`
- [[RSL_RL_Config_Discovery_Smoke]]

## Boundary

No non-Warp dependency install, broad dependency repair, `packaging` repair, `psutil` repair, PPO update, training, micro-training, checkpoint, video, or real robot control was performed.

## Next Action

Run a separate RSL-RL entry point compatibility / `pxr` dependency metadata investigation gate. Do not install a `pxr` provider without local metadata confirmation and a decision report.
