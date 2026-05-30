---
title: IsaacLab Empty Scene Headless Test
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, isaaclab, headless, smoke]
source: p4_isaaclab_empty_scene_gate
status: skipped
---

# IsaacLab Empty Scene Headless Test

The empty-scene headless test was skipped because Isaac Lab was not installed. The install gate stopped first on WSL memory below the official Isaac Sim minimum.

Intended command after install:

```bash
./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

No viewer, RL training, env-count scaling, or real robot control was started.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
