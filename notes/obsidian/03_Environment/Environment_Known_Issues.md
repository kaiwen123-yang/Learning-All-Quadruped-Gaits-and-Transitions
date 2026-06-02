---
title: Environment Known Issues
date: 2026-06-02
status: active
tags:
  - allgaits
  - environment
  - wsl
---

# Environment Known Issues

Current blocker: WSL command execution timed out during the P6.6/P7/P8 megarun preflight.

Carried known issues:

- `pip check` is not clean.
- `packaging==26.2` conflict remains.
- `psutil==7.2.2` conflict remains.
- GPU reset path remains unresolved.
- Clean Isaac close remains controlled through parent/child termination.

No package install, dependency repair, CUDA change, driver change, ROS2 change, or shell profile edit was performed in this round.

Required links:
[[IsaacLab_Engineering_Port_Route]]
[[IsaacGym_Strict_Route_Final_Decision]]
[[AllGaits_Go2_RL_Task_Skeleton]]
[[P6_5_Small_Controlled_Training_Smoke]]
[[P7_Evaluation_Logging_Harness]]
[[P8_Small_Controlled_Training_Smoke]]
[[Claim_Boundary_Matrix]]
[[No_Performance_Claim_Boundary]]
