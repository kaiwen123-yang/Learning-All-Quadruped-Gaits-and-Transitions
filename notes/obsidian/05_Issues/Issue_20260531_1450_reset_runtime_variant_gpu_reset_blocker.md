---
title: Reset Runtime Variant GPU Reset Blocker
status: open
updated: 2026-05-31T14:50:29+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_7
---

# Reset Runtime Variant GPU Reset Blocker

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

Issue: CUDA/default Isaac Lab empty-scene reset hangs at efore_reset after PhysX GPU solver and broadphase fallback warnings.

Evidence: CPU reset reaches fter_reset, so the blocker appears variant-sensitive rather than a generic AppLauncher or SimulationContext failure.

Remaining blocker: one-step confirmation for the CPU reset variant was not run because WSL exec became unavailable after the CPU reset run. Visible WSL client processes belonged to another project and were not terminated.

Next action: rerun CPU one-step confirmation once WSL exec is available; if it passes, authorize Go2 normalization/import with CPU-only constraints.
