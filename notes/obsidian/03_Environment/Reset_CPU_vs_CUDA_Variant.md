---
title: Reset CPU vs CUDA Variant
status: updated
updated: 2026-05-31T16:26:51+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_8
---

# Reset CPU vs CUDA Variant

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

CPU and CUDA reset paths remain split.

- CUDA/default reset variants hang at efore_reset after PhysX GPU solver and broadphase fallback warnings.
- CPU variant via SimulationCfg(device="cpu") reaches reset and finite stepping.
- CPU shutdown remains blocked: close_called=true, close_returned=false.

This is diagnostic evidence for the Isaac Lab engineering port only, not strict reproduction.
