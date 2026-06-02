---
title: Trainer Compatible Reset Step Smoke
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - p6_4_2
  - isaaclab
  - go2
  - smoke
source: LONGRUN_P6_4_2_WARP_IMPORT_AND_RSL_RL_CONFIG_COMPATIBILITY_SAFE
status: skipped
---

# Trainer Compatible Reset Step Smoke

This smoke was skipped in P6.4.2 because [[RSL_RL_Config_Discovery_Smoke]] failed after the Warp fix on `ModuleNotFoundError: No module named 'pxr'`.

Recorded result:
- attempted: `false`
- step_count_completed: `0`
- child process started: `false`
- cleanup: `not_started_no_child_process`
- no optimizer: `true`
- no training update: `true`
- checkpoint created: `false`

It remains pending behind the config discovery blocker. This is not training, not locomotion evidence, and not real robot safety evidence.
