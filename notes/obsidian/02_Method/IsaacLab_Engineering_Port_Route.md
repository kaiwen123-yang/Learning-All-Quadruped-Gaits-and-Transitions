---
title: IsaacLab Engineering Port Route
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, isaaclab, engineering-port, go2]
source: p4_isaaclab_go2_port_asset_gate
status: active_blocked_before_install
---

# IsaacLab Engineering Port Route

P4 switches from [[Strict_IsaacGym_Reproduction_Route]] to an Isaac Lab engineering port. This is not strict reproduction of [[AllGaits_2411_04787v1]] because the original paper stack is Isaac Gym + PhysX + Unitree Go1 + PPO, while this port targets Isaac Lab / Isaac Sim 5.x and Go2 URDF.

Target route:

- Isaac Lab `v2.3.2`, commit `37ddf62`
- Isaac Sim 5.x
- Python 3.11
- PyTorch `2.7.0+cu128`
- Go2 URDF asset from `/mnt/c/Users/ykw/Desktop/Go2_URDF.zip`

Current status: Go2 asset and mapping gates passed; install/headless is blocked because WSL-visible RAM is below the official Isaac Sim 5.1 minimum.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
