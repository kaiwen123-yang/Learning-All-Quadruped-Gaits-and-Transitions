---
title: Issue 20260602 1330 P6.4.3 PXR Provider Not Confirmed
created: 2026-06-02
updated: 2026-06-02
tags: [allgaits, issue, p6_4_3, pxr, rsl_rl]
source: LONGRUN_P6_4_3_PXR_IMPORT_PATH_AND_RSL_RL_ENTRYPOINT_COMPATIBILITY_SAFE
status: open
---

# Issue 20260602 1330 P6.4.3 PXR Provider Not Confirmed

Symptom: RSL-RL config discovery fails when importing the registered env cfg and agent cfg entry points.

Error: `ModuleNotFoundError: No module named 'pxr'`

Evidence:
- [[PXR_Dependency_Metadata_Audit]]
- [[IsaacLab_Wrapper_Python_Path]]
- [[RSL_RL_Config_Discovery_Smoke]]

Resolution in this gate: not resolved. No guessed pxr/USD package install, broad dependency repair, PPO update, training, checkpoint, or real robot control occurred.

Next action: local Isaac Sim pxr provider or AppLauncher bootstrap path investigation.
