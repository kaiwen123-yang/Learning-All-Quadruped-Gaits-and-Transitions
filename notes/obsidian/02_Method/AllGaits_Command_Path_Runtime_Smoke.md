---
title: AllGaits Command Path Runtime Smoke
created: 2026-05-31
updated: 2026-05-31
tags:
  - allgaits
  - p6_3
  - cpg
  - ik
  - command-path
  - runtime
source: LONGRUN_P6_3_ALLGAITS_GO2_COMMANDED_RESET_STEP
status: passed
---

# AllGaits Command Path Runtime Smoke

Runtime path:

`a=[mu, omega] -> CPG -> foot target -> IK -> q_des -> blend -> q_cmd -> Isaac Lab joint-position target -> step`.

P6.3 passed one `trot` commanded snapshot and then one safe snapshot for each of 9 gait templates. This uses [[AllGaits_Go2_Adapter_Skeleton]], [[AllGaits_Action_To_Command_Gap]], [[AllGaits_PatternFormation_to_IK]], and [[Go2_IK_Solver_Design]].

The result is a smoke test only. It is not a gait cycle, not training, and not paper reproduction. See [[No_Performance_Claim_Boundary]].
