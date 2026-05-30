---
title: Go2 URDF Import Smoke
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, go2, urdf, isaaclab, smoke]
source: p4_go2_import_smoke
status: skipped_empty_scene_not_passed
---

# Go2 URDF Import Smoke

The Go2 URDF import / USD conversion smoke was skipped because Isaac Lab import failed on the NVIDIA Omniverse EULA prompt and empty-scene headless did not pass.

The stdlib audit confirms the URDF parses, meshes are present, and 12 movable joints exist. Future import work should use the official converter at `$WORKSPACE_ROOT/external/IsaacLab/scripts/tools/convert_urdf.py` after import/headless passes.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Import_Test]] [[00_Project_Index]]
