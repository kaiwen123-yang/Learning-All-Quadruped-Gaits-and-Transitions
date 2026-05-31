---
title: P6.3 AllGaits Go2 Commanded Reset Step
created: 2026-05-31
updated: 2026-05-31
tags:
  - allgaits
  - p6_3
  - go2
  - isaaclab
  - command-path
  - smoke
source: LONGRUN_P6_3_ALLGAITS_GO2_COMMANDED_RESET_STEP
status: passed
---

# P6.3 AllGaits Go2 Commanded Reset Step

P6.3 uses [[P6_2_IK_PD_Command_Path_Design_Gate]], [[AllGaits_PatternFormation_to_IK]], and [[Go2_IK_Solver_Design]] to run bounded Go2 joint-position target snapshots in [[IsaacLab_Engineering_Port_Route]].

Results:
- neutral hold: passed controlled termination.
- tiny perturbation: passed controlled termination.
- single gait commanded snapshot: `trot`, passed controlled termination.
- all-9-gait commanded snapshot: 9/9 passed, one step per gait.

See [[Safe_Joint_Target_Command_Smoke]], [[AllGaits_Command_Path_Runtime_Smoke]], [[Joint_Reorder_Runtime_Validation]], and [[No_Performance_Claim_Boundary]].

This is not [[IsaacGym_Strict_Route_Final_Decision]], not training, not locomotion quality evidence, and not real robot safety evidence.
