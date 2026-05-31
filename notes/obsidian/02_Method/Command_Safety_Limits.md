---
title: Command Safety Limits
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [allgaits, safety, command-path, go2]
source: docs/p6_2_command_safety_limits.md
status: active
---

# Command Safety Limits

P6.2 command limits:

- Joint limit margin: `0.05 rad`.
- Max offline joint delta from nominal: `0.15 rad`.
- Max pattern-derived foot delta: `0.015 m`.
- No real robot control.
- No training.

These limits gate [[AllGaits_PatternFormation_to_IK]], [[Go2_IK_Solver_Design]], and [[Go2_Joint_Target_Smoke]].

This note supports [[No_Performance_Claim_Boundary]] and [[AllGaits_Action_To_Command_Gap]].
