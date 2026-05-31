---
title: IsaacLab CPU Shutdown Cleanup Policy
status: process_isolated_controlled_termination_required
updated: 2026-05-31T16:49:54+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_9
---

# IsaacLab CPU Shutdown Cleanup Policy

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[IsaacLab_CPU_Shutdown_Cleanup_Policy]] [[Process_Isolated_CPU_Smoke_Runner]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

P4.1.9 establishes the CPU-only shutdown policy for Isaac Lab smoke tests.

The child process completes CPU reset and 20 steps, writes JSON before close, then hangs in simulation_app.close(). The parent process terminates only the child process group and verifies no exact child process remains.

Policy: process_isolated_controlled_termination_required.

Clean close remains unresolved. Training, performance claims, and paper reproduction claims remain forbidden.
