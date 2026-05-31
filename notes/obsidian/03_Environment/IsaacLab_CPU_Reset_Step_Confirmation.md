---
title: IsaacLab CPU Reset Step Confirmation
status: cpu_steps_passed_shutdown_hang_controlled
updated: 2026-05-31T16:26:51+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_8
---

# IsaacLab CPU Reset Step Confirmation

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

P4.1.8 confirms SimulationCfg(device="cpu") can reset and step the empty scene.

Results:

- CPU one-step: eset_success=true, step_count_completed=1, close_called=true, close_returned=false.
- CPU twenty-step: eset_success=true, step_count_completed=20, close_called=true, close_returned=false.
- Cleanup was controlled by 	imeout -k; no exact debug-script leftover remained.
- WSL exec reached WSL_EXEC_OK after the runs, so the P4.1.7 WSL exec outage did not recur.

Final gate status: cpu_steps_passed_shutdown_hang_controlled.
