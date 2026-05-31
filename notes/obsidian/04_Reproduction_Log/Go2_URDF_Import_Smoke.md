---
title: Go2 URDF Import Smoke
created: 2026-05-30T23:35:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, go2, urdf, isaaclab, usd]
source: p4_1_2_dependency_repair_headless_go2
status: skipped_empty_scene_failed
---

# Go2 URDF Import Smoke

Skipped because empty-scene headless failed on `hid`. No USD conversion was attempted.

The stdlib Go2 asset audit remains valid: 12 movable joints and mapping `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`. Known config issue remains `Fl_thigh_joint -> FL_thigh_joint`.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]] [[00_Project_Index]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5

Status: `skipped_finite_empty_scene_failed`.

The finite Isaac Lab empty-scene shutdown gate failed with `finite_empty_scene_timeout`, so no Go2 import/USD smoke was run. No converter invocation, USD output, asset spawn, training, viewer run, or real robot control was attempted.

Related: [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->
