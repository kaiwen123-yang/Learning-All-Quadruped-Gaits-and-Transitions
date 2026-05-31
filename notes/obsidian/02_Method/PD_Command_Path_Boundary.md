---
title: PD Command Path Boundary
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [allgaits, pd, command-path, boundary]
source: docs/p6_2_pd_command_path_boundary.md
status: active
---

# PD Command Path Boundary

The paper chain uses desired joint positions from [[Go2_IK_Solver_Design]] tracked by PD torque.

P6.2 records the formula:

`tau = Kp * (q_des - q) + Kd * (dq_des - dq)`

The normal tests do not send torque. [[Go2_Joint_Target_Smoke]] used Isaac Lab position targets only. This remains [[IsaacLab_Engineering_Port_Route]] work and not strict [[IsaacGym_Strict_Route_Final_Decision]] reproduction.
