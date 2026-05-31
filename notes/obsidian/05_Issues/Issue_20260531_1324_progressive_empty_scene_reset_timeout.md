---
title: Issue 20260531 1324 Progressive Empty Scene Reset Timeout
created: 2026-05-31T13:24:00+08:00
updated: 2026-05-31T13:24:00+08:00
tags: [allgaits, issue, isaaclab, reset, p4-1-6]
source: p4_1_6_progressive_empty_scene_debug
status: open
---

# Issue 20260531 1324 Progressive Empty Scene Reset Timeout

## Symptom

The reset-only progressive empty-scene mode timed out after writing `before_reset`.

## Evidence

- AppLauncher-only passed.
- SimulationContext-only passed.
- Reset-only wrote `after_sim_context` and `before_reset`.
- No `after_reset` marker was written.
- PhysX GPU solver and broadphase pipeline fallback warnings appeared after `before_reset`.

## Boundary

No Go2 import, USD conversion, P5/P6, training, real robot control, or strict reproduction claim was made.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]
