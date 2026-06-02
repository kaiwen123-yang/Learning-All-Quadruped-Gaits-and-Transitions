---
title: Issue 20260602 1643 Megarun P6.6 P7 P8 WSL Exec Unavailable
date: 2026-06-02
status: open
tags:
  - issue
  - wsl
  - p6-6
  - p7
  - p8
---

# Issue 20260602 1643 Megarun P6.6 P7 P8 WSL Exec Unavailable

Symptom: WSL command execution timed out before runtime.

Evidence:

- read-only `wsl bash -lc ...` probes timed out
- `wsl echo WSL_EXEC_OK` timed out
- PowerShell liveness passed
- `wsl --status` returned status text
- `\\wsl.localhost` remained readable

Impact:

- P6.6 evidence package limited to blocker documentation
- P7 checkpoint rollout skipped
- P8-A/P8-B/P8-C skipped

Safety result: no package install, runtime, optimizer update, checkpoint creation, video, GPU reset, real robot control, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, or strict reproduction claim.

Required links:
[[IsaacLab_Engineering_Port_Route]]
[[IsaacGym_Strict_Route_Final_Decision]]
[[AllGaits_Go2_RL_Task_Skeleton]]
[[P6_5_Small_Controlled_Training_Smoke]]
[[P7_Evaluation_Logging_Harness]]
[[P8_Small_Controlled_Training_Smoke]]
[[Claim_Boundary_Matrix]]
[[No_Performance_Claim_Boundary]]
