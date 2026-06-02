---
title: Issue 20260602 1208 P6.4.1 Runtime Resume RSL-RL Warp Missing
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - issue
  - rsl_rl
  - isaaclab
  - dependency
source: P6_4_1_RUNTIME_RESUME_AFTER_WSL_RECOVERY
status: open
---

# Issue 20260602 1208 P6.4.1 Runtime Resume RSL-RL Warp Missing

## Symptom

WSL command execution recovered and Isaac Lab import/Torch smoke passed, but RSL-RL config discovery failed when importing the registered env cfg and agent cfg entry points.

Error:

`ModuleNotFoundError: No module named 'warp'`

## Evidence

- `reports/p6_4_1/rsl_rl_config_discovery_smoke.json`
- `logs/p6_4_1_resume/rsl_rl_config_discovery_smoke_resume.log`
- [[RSL_RL_Config_Discovery_Smoke]]

## Boundary

No package install, package repair, `warp-lang` install, `packaging` repair, `psutil` repair, PPO update, training, micro-training, checkpoint, video, or real robot control was performed.

## Next Action

Run a focused RSL-RL config compatibility fix for the missing `warp` import path. If it requires dependency repair, request separate explicit approval first.
