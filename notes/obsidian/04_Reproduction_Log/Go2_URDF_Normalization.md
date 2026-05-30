---
title: Go2 URDF Normalization
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, go2, urdf, normalization, isaaclab]
source: p4_1_go2_urdf_gate
status: skipped_empty_scene_not_passed
---

# Go2 URDF Normalization

The normalization script was added, but normalization was not run in P4.1 because Isaac Lab import failed and empty-scene headless did not pass.

Planned generated output:

`$WORKSPACE_ROOT/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`

Rules:

- Do not modify the original URDF archive or unpacked source URDF.
- Rewrite `package://go2_description/dae/...` only in the generated copy.
- Preserve joint names and AllGaits mapping.
- Keep mapping `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Record known config issue: `Fl_thigh_joint` should be `FL_thigh_joint`.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Issue_20260530_2105_go2_config_joint_case_mismatch]] [[00_Project_Index]]

