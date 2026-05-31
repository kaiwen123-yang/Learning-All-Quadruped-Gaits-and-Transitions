---
title: Issue 20260531 1235 Finite Empty Scene Or Go2 Timeout
created: 2026-05-31T12:35:00+08:00
updated: 2026-05-31T12:35:00+08:00
tags: [allgaits, issue, isaaclab, p4-1-5]
source: p4_1_5_finite_empty_scene_go2_gate
status: open
---

# Issue 20260531 1235 Finite Empty Scene Or Go2 Timeout

## Symptom

The finite empty-scene shutdown script reached AppLauncher and SimulationContext-related output but did not reach the finite setup-complete marker or write JSON before timeout.

## Classification

`finite_empty_scene_timeout`

## Impact

Go2 URDF normalization, Go2 URDF import/USD smoke, P5 skeleton, and P6 smoke were skipped.

## Boundary

No dependency repair, package install, training, viewer run, USD conversion, real robot control, performance claim, convergence claim, paper reproduction claim, or strict reproduction claim was made.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]]
