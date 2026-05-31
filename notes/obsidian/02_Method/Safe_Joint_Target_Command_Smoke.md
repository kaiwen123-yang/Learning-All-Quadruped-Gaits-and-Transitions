---
title: Safe Joint Target Command Smoke
created: 2026-05-31
updated: 2026-05-31
tags:
  - allgaits
  - p6_3
  - go2
  - isaaclab
  - safety
  - smoke
source: LONGRUN_P6_3_ALLGAITS_GO2_COMMANDED_RESET_STEP
status: passed_controlled_termination
---

# Safe Joint Target Command Smoke

The P6.3 command smoke sends only Isaac Lab joint-position targets after [[Command_Safety_Limits]] validation.

Runtime gates:
- CPU-only simulation.
- parent/child isolation.
- timeout.
- `max_delta <= 0.03 rad`.
- no torque control.
- no training.
- no real robot control.

This extends [[Go2_Joint_Target_Smoke]] and remains bounded by [[No_Performance_Claim_Boundary]].
