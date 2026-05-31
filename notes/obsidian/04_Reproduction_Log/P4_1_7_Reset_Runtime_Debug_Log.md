---
title: P4 1 7 Reset Runtime Debug Log
status: partial_blocked
updated: 2026-05-31T14:50:29+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_7
---

# P4 1 7 Reset Runtime Debug Log

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

Branch: epro/isaaclab-reset-runtime-variant-debug
Base commit: 796350d

Results:

- default_reset: timeout at efore_reset.
- default_reset_no_camera: timeout at efore_reset.
- default_reset_no_render: timeout at efore_reset.
- warmup_then_reset: timeout at efore_reset.
- cpu_device_reset: reset passed, reached fter_reset; close called but did not return.
- cuda_device_reset: not run because WSL exec became unavailable.
- cpu_or_non_gpu_physics_pipeline_reset: not run because WSL exec became unavailable.

No Go2 import, USD conversion, P5/P6, training, performance claim, convergence claim, paper reproduction claim, strict reproduction claim, or real robot control occurred in this round.
