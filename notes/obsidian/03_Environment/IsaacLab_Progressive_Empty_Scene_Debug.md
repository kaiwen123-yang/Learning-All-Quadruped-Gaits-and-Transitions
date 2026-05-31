---
title: IsaacLab Progressive Empty Scene Debug
created: 2026-05-31T13:24:00+08:00
updated: 2026-05-31T13:24:00+08:00
tags: [allgaits, isaaclab, headless, p4-1-6]
source: p4_1_6_progressive_empty_scene_debug
status: blocked_at_reset
---

# IsaacLab Progressive Empty Scene Debug

## Goal

Isolate whether the empty-scene blocker is AppLauncher, SimulationContext, reset, step, or close.

## Result

- AppLauncher-only: `passed`
- SimulationContext-only: `passed`
- Reset-only: `timeout`
- One-step: `skipped_after_reset_timeout`
- Twenty-step: `skipped_after_reset_timeout`
- Empty scene gate: `blocked_at_reset`

## Interpretation

AppLauncher startup and SimulationContext construction are not the current blocker. The reset-only run wrote `before_reset`, then timed out without `after_reset`.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]
