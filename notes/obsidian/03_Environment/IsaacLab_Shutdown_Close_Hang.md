---
title: IsaacLab Shutdown Close Hang
status: controlled_policy_available
updated: 2026-05-31T16:49:54+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_9
---

# IsaacLab Shutdown Close Hang

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[IsaacLab_CPU_Shutdown_Cleanup_Policy]] [[Process_Isolated_CPU_Smoke_Runner]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

simulation_app.close() still does not return in bounded time. P4.1.9 did not find a safe alternate close API by source inspection.

The current mitigation is process isolation and controlled parent cleanup. This is acceptable only for bounded CPU-only smoke tests.
