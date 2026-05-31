---
title: P4.1.5 Finite Empty Scene Go2 Gate Log
created: 2026-05-31T12:35:00+08:00
updated: 2026-05-31T12:35:00+08:00
tags: [allgaits, isaaclab, go2, p4-1-5]
source: p4_1_5_finite_empty_scene_go2_gate
status: blocked_finite_empty_scene_timeout
---

# P4.1.5 Finite Empty Scene Go2 Gate Log

## Result

- Branch: `repro/isaaclab-finite-empty-scene-go2-gate`
- Isaac Lab import: `passed`
- Torch Blackwell smoke: `passed`
- Previous official timeout interpretation: `clean_start_timeout_candidate`
- Finite empty-scene shutdown: `failed`
- Failure type: `finite_empty_scene_timeout`
- Go2 URDF normalization: `skipped`
- Go2 URDF import/USD smoke: `skipped`
- P5 skeleton: `skipped`
- P6 training smoke: `skipped_this_round`

## Runtime

The finite script reached AppLauncher and SimulationContext-related output, but did not reach the finite setup-complete marker or write runtime JSON before timeout.

## Safety Boundary

No dependency repair, package install, shell profile edit, training, viewer run, USD conversion, real robot control, performance claim, convergence claim, paper reproduction claim, or strict reproduction claim was made.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]] [[Issue_20260531_1235_finite_empty_scene_or_go2_timeout]]
