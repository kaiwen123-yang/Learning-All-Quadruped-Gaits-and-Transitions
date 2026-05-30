---
title: AllGaits to Go2 Port Decision
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, go2, isaaclab, decision]
source: p4_supervisor_decision
status: accepted
---

# AllGaits To Go2 Port Decision

Decision: strict Isaac Gym reproduction remains closed as `blocked_on_torch_sm120`; P4 proceeds only as an Isaac Lab engineering port.

This means future reports must separate:

- strict reproduction attempt: attempted and blocked by hardware/software stack;
- engineering port: ongoing Isaac Lab / Go2 migration.

The Go2 asset can be used for the engineering port, but it cannot be described as reproducing the paper's Unitree Go1 Isaac Gym stack.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
