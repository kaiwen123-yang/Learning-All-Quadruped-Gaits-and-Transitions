---
title: Go2 Joint Target Smoke
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [go2, isaaclab, smoke, p6-2]
source: reports/p6_2/go2_joint_target_smoke_result.json
status: done
---

# Go2 Joint Target Smoke

Result: `go2_joint_target_smoke_passed_controlled_termination`.

The smoke used [[IsaacLab_Joint_Target_API]] and [[Command_Safety_Limits]]. It validated runtime Go2 joint order, applied a neutral position target, and stepped 5 times under CPU-only parent/child isolation.

`simulation_app.close()` still did not return; parent termination remains required through [[IsaacLab_CPU_Shutdown_Cleanup_Policy]].

This is not training, not locomotion validation, not strict [[IsaacGym_Strict_Route_Final_Decision]] reproduction, and not real robot safety evidence. See [[No_Performance_Claim_Boundary]].
