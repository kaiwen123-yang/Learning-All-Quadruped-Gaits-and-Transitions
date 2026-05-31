---
title: Reset CPU vs CUDA Variant
status: partial
updated: 2026-05-31T14:50:29+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_7
---

# Reset CPU vs CUDA Variant

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

Local SimulationCfg supports device. CPU reset was tested via SimulationCfg(device="cpu") and reached fter_reset. CUDA/default reset variants hang at efore_reset.

No safe direct SimulationCfg field was found for use_gpu_pipeline, roadphase, or ackend; the CPU/non-GPU physics path is currently represented by the CPU device variant.
