---
title: IsaacLab Shutdown Close Hang
status: open
updated: 2026-05-31T16:26:51+08:00
tags:
  - allgaits
  - isaaclab
  - p4_1_8
---

# IsaacLab Shutdown Close Hang

Links: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Reset_Runtime_Variant_Debug]] [[IsaacLab_CPU_Reset_Step_Confirmation]] [[IsaacLab_Shutdown_Close_Hang]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

simulation_app.close() does not return in bounded time after successful CPU reset and step checks.

The close hang is independent of CPU reset/step success. It is currently controlled by external 	imeout -k, with no exact leftover debug-script process after cleanup scans.

Next action: run a focused shutdown/cleanup gate before Isaac-based Go2 import. Pure Go2 normalization may proceed separately as asset processing.
