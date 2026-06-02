---
title: Trainer Compatible Reset Step Smoke
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - isaaclab
  - go2
  - smoke
source: P6_4_1_RUNTIME_RESUME_AFTER_WSL_RECOVERY
status: skipped
---

# Trainer Compatible Reset Step Smoke

The intended smoke would instantiate `AllGaits-Go2-RL-Smoke-v0`, reset the env, apply the bounded trot action, and step at most 20 times under CPU-only parent/child isolation.

It was not run on 2026-06-02 because [[RSL_RL_Config_Discovery_Smoke]] failed first on `ModuleNotFoundError: No module named 'warp'`.

Recorded result:
- attempted: `false`
- step_count_completed: `0`
- child process started: `false`
- cleanup: `not_started_no_child_process`
- no optimizer: `true`
- no training update: `true`
- checkpoint created: `false`

This smoke remains pending behind the RSL-RL config compatibility blocker. It is not training, not locomotion evidence, and not real robot safety evidence.
