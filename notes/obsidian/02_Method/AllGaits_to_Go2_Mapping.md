---
title: AllGaits to Go2 Mapping
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, go2, mapping, isaaclab]
source: p4_go2_leg_order_mapping
status: active
---

# AllGaits To Go2 Mapping

AllGaits uses leg order `[FR, FL, HR, HL]`. Go2 URDF uses rear-leg names `RR` and `RL`, so the required mapping is:

```text
FR -> FR
FL -> FL
HR -> RR
HL -> RL
```

Recommended 12-joint control order:

```text
FR_hip_joint, FR_thigh_joint, FR_calf_joint,
FL_hip_joint, FL_thigh_joint, FL_calf_joint,
RR_hip_joint, RR_thigh_joint, RR_calf_joint,
RL_hip_joint, RL_thigh_joint, RL_calf_joint
```

The Go2 URDF movable order is `FL, FR, RL, RR`, so action/observation tensors need an explicit reorder. The AllGaits-order to URDF-order index map is `[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
