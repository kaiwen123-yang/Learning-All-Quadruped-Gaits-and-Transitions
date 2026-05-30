---
title: Issue 20260530 2100 IsaacLab WSL Memory Below Minimum
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [issue, isaaclab, wsl, memory]
source: p4_isaaclab_preflight
status: resolved_for_install_import_headless_under_user_24g_policy
---

# Issue 20260530 2100 IsaacLab WSL Memory Below Minimum

WSL originally exposed about 15 GiB RAM. Official Isaac Sim / Isaac Lab guidance lists 32 GB RAM or more. P4 correctly stopped before creating `allgaits-isaaclab-py311` or installing Isaac Lab / Isaac Sim.

P4.1 correction: the previous wording `isaaclab_install_failed` was incorrect because installation had not started. The corrected failure type is `blocked_by_wsl_memory_preflight`.

After the user updated WSL memory, P4.1 observed about 23.47 GiB RAM and 64 GiB swap. This is still below official guidance, but the user accepted it only for install/import/headless/asset smoke. Training remains blocked.

Current blocker moved to [[Issue_20260530_2240_isaacsim_eula_import_gate]].

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Install_Log]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Issue_20260530_2240_isaacsim_eula_import_gate]] [[00_Project_Index]]
