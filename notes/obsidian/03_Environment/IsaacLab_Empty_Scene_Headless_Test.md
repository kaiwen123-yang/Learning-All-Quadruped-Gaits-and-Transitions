---
title: IsaacLab Empty Scene Headless Test
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, isaaclab, headless, smoke]
source: p4_isaaclab_empty_scene_gate
status: skipped_import_gate_failed
---

# IsaacLab Empty Scene Headless Test

The empty-scene headless test was skipped because Isaac Lab import failed on the NVIDIA Omniverse EULA prompt.

Intended command after install:

```bash
./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

No viewer, RL training, env-count scaling, or real robot control was started.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Import_Test]] [[00_Project_Index]]
