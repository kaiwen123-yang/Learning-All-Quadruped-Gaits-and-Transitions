---
title: CPU Step Confirmation Close Hang
status: open
updated: 2026-05-31T16:26:51+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_8
---

# CPU Step Confirmation Close Hang

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

Issue: CPU reset and stepping pass, but simulation_app.close() does not return.

Evidence: one-step and twenty-step both reached fter_step; both stayed at efore_close until 	imeout -k returned status 124. Cleanup scans found no exact leftover debug-script process.

Classification: cpu_steps_passed_shutdown_hang_controlled.

Next action: shutdown/cleanup gate before Isaac-based Go2 import.
