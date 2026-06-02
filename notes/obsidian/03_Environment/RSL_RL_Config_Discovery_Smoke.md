---
title: RSL-RL Config Discovery Smoke
created: 2026-06-02
updated: 2026-06-02
tags:
  - allgaits
  - p6_4_1
  - rsl_rl
  - isaaclab
  - blocker
source: P6_4_1_RUNTIME_RESUME_AFTER_WSL_RECOVERY
status: failed
---

# RSL-RL Config Discovery Smoke

The runtime resume gate ran `scripts/test_rsl_rl_config_discovery_smoke.py` in `allgaits-isaaclab-py311`.

Results:
- WSL command execution: restored.
- Isaac Lab import: passed.
- Torch smoke: passed with Torch `2.7.0+cu128`, CUDA `12.8`, capability `[12, 0]`.
- `rsl_rl`: importable through `rsl-rl-lib==3.1.2`.
- Gymnasium spec for `AllGaits-Go2-RL-Smoke-v0`: available.
- Env cfg import: failed, `ModuleNotFoundError: No module named 'warp'`.
- Agent cfg import: failed, `ModuleNotFoundError: No module named 'warp'`.

The smoke did not call `train.py`, instantiate `OnPolicyRunner`, run PPO, create a checkpoint, or train. The next gate is a config compatibility fix for the missing `warp` import path, not [[PPO_Training_Setup]].

Related: [[P6_4_1_Trainer_Compatible_Env_Integration]], [[Trainer_Compatible_Reset_Step_Smoke]], [[No_Training_Boundary]], [[IsaacLab_Resolver_Conflicts]].
