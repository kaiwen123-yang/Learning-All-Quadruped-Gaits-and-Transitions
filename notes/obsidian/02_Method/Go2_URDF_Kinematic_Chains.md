---
title: Go2 URDF Kinematic Chains
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [allgaits, go2, urdf, kinematics]
source: reports/p6_2/go2_kinematic_chain_audit.md
status: done
---

# Go2 URDF Kinematic Chains

The normalized Go2 URDF provides four 3-DOF chains used by [[Go2_IK_Solver_Design]]:

- FR: `FR_hip_joint -> FR_thigh_joint -> FR_calf_joint -> FR_foot_joint`.
- FL: `FL_hip_joint -> FL_thigh_joint -> FL_calf_joint -> FL_foot_joint`.
- RR: `RR_hip_joint -> RR_thigh_joint -> RR_calf_joint -> RR_foot_joint`.
- RL: `RL_hip_joint -> RL_thigh_joint -> RL_calf_joint -> RL_foot_joint`.

Joint axes are hip `+X`, thigh `+Y`, and calf `+Y`. Rear thigh limits differ from front thigh limits.

AllGaits mapping remains [[AllGaits_to_Go2_Mapping]]: `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.

Required raw-to-control reorder: `[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.

This belongs to [[AllGaits_Go2_Adapter_Skeleton]] and [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]], not the strict [[IsaacGym_Strict_Route_Final_Decision]].
