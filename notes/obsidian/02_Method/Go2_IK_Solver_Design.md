---
title: Go2 IK Solver Design
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [allgaits, go2, ik, dls]
source: src/allgaits/isaaclab_port/ik_solver.py
status: done
---

# Go2 IK Solver Design

P6.2 uses URDF-driven damped least-squares numeric IK. It does not use analytic IK yet because sign and mirror conventions should remain derived from [[Go2_URDF_Kinematic_Chains]] FK.

Nominal leg pose: `[0.0, 0.8, -1.5]`.

The solver reports residual, iteration count, and limit projection status. It feeds [[AllGaits_PatternFormation_to_IK]] and [[PD_Command_Path_Boundary]].

This reduces [[AllGaits_Action_To_Command_Gap]] to a partially resolved offline command-path state, still under [[No_Performance_Claim_Boundary]].
