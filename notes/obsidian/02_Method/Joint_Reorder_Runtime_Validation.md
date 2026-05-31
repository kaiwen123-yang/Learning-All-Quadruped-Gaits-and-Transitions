---
title: Joint Reorder Runtime Validation
created: 2026-05-31
updated: 2026-05-31
tags:
  - allgaits
  - p6_3
  - go2
  - joint-order
  - validation
source: LONGRUN_P6_3_ALLGAITS_GO2_COMMANDED_RESET_STEP
status: passed
---

# Joint Reorder Runtime Validation

P6.3 validates runtime Go2 joint names before sending any command.

Required reorder:

`[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`

This links [[Go2_Joint_Order_and_Leg_Mapping]], [[Go2_URDF_Kinematic_Chains]], [[IsaacLab_Joint_Target_API]], and [[Safe_Joint_Target_Command_Smoke]].

Known issue remains: `Fl_thigh_joint` should be `FL_thigh_joint` in upstream-style config references.
