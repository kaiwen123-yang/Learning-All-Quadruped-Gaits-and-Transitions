---
title: PhysX GPU Pipeline Reset Warnings
status: open
updated: 2026-05-31T14:50:29+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_7
---

# PhysX GPU Pipeline Reset Warnings

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

The failed CUDA/default reset variants report PhysX GPU pipeline fallback warnings immediately after efore_reset:

- GPU solver pipeline failed and switched to software.
- GPU broadphase pipeline failed and switched to software.

No fatal runtime marker, OOM marker, traceback, CUDA exception, or missing dependency marker was found in the captured reset logs.
