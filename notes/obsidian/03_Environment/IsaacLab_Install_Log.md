---
title: IsaacLab Install Log
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, isaaclab, install, blocker]
source: p4_isaaclab_preflight
status: blocked_before_install
---

# IsaacLab Install Log

No Isaac Lab install was attempted. No `allgaits-isaaclab-py311` environment was created.

Reason: official Isaac Sim 5.1 minimum RAM is 32 GB, while this WSL instance exposes about 15 GiB.

External repo state:

- `$WORKSPACE_ROOT/external/IsaacLab`
- tag `v2.3.2`
- commit `37ddf62`

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
