---
title: Process Isolated CPU Smoke Runner
status: available
updated: 2026-05-31T16:49:54+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_9
---

# Process Isolated CPU Smoke Runner

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[IsaacLab_CPU_Shutdown_Cleanup_Policy]] [[Process_Isolated_CPU_Smoke_Runner]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

The parent/child runner consists of:

- scripts/run_isaaclab_cpu_step_child.py
- scripts/run_isaaclab_cpu_step_parent.py

The child writes reset/step success JSON before close. The parent starts the child in a new process group, waits for the child JSON, then terminates that process group if close hangs.

P4.1.9 result: process_isolated_cpu_smoke_passed_controlled_termination.
