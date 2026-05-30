---
title: Go2 URDF Import Smoke
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, go2, urdf, isaaclab, smoke]
source: p4_go2_import_smoke
status: skipped
---

# Go2 URDF Import Smoke

The Go2 URDF import / USD conversion smoke was skipped because Isaac Lab install and empty-scene headless did not run.

The stdlib audit confirms the URDF parses, meshes are present, and 12 movable joints exist. Future import work should use the official Isaac Sim / Isaac Lab URDF importer API for the installed version.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
