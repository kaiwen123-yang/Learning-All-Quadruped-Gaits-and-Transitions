---
title: IsaacLab Reset Runtime Variant Debug
status: partial_blocked
updated: 2026-05-31T14:50:29+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_7
---

# IsaacLab Reset Runtime Variant Debug

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

P4.1.7 isolates the sim.reset() hang from P4.1.6. CUDA/default reset, no-camera reset, no-render reset, and warmup-then-reset all stop at efore_reset after PhysX GPU solver and broadphase fallback warnings.

SimulationCfg(device="cpu") reaches fter_reset, so CPU reset is the first successful reset variant. Close is still separate: close_called=true, close_returned=false.

Gate status: eset_passed_step_unconfirmed_wsl_exec_unavailable. One-step confirmation is still pending because WSL exec became unavailable after CPU reset and visible WSL client processes belonged to another project.
