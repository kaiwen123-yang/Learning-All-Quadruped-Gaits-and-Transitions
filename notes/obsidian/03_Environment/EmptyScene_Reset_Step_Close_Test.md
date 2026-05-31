---
title: EmptyScene Reset Step Close Test
created: 2026-05-31T13:24:00+08:00
updated: 2026-05-31T13:24:00+08:00
tags: [allgaits, isaaclab, reset, p4-1-6]
source: p4_1_6_progressive_empty_scene_debug
status: blocked_at_reset
---

# EmptyScene Reset Step Close Test

## Result

- Reset-only: `timeout`
- One-step: `skipped_after_reset_timeout`
- Twenty-step: `skipped_after_reset_timeout`
- Last successful stage: `after_sim_context`
- Blocker: `before_reset`

The reset-only log showed PhysX GPU solver and broadphase pipeline fallback warnings after `before_reset`, then no `after_reset` marker.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]
