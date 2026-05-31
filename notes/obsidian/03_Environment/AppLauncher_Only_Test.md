---
title: AppLauncher Only Test
created: 2026-05-31T13:24:00+08:00
updated: 2026-05-31T13:24:00+08:00
tags: [allgaits, isaaclab, applauncher, p4-1-6]
source: p4_1_6_progressive_empty_scene_debug
status: passed
---

# AppLauncher Only Test

## Result

- Mode: `app_launcher_only`
- Status: `passed`
- `after_app_launcher`: written
- `close_called`: `true`
- `close_returned`: `false`

`simulation_app.close()` appears to end the Kit/Python path before an `after_close` marker is written, but the process returned with exit code 0 and no leftover progressive process remained.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Progressive_Empty_Scene_Debug]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]
