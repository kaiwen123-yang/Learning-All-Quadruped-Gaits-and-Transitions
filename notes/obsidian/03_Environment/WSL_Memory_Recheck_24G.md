---
title: WSL Memory Recheck 24G
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, wsl, memory, isaaclab, gate]
source: p4_1_isaaclab_24g_gate
status: passed_for_install_import_headless_only
---

# WSL Memory Recheck 24G

Previous P4 preflight saw about 15 GiB WSL-visible RAM. After the user updated `%UserProfile%\.wslconfig` and restarted WSL, P4.1 observed about 23.47 GiB RAM and 64 GiB swap.

Official Isaac Lab / Isaac Sim guidance still recommends 32 GB RAM or more. The user accepted 24 GB WSL RAM plus 64 GB swap only for install/import/headless/asset smoke, not training.

- `blocked_by_wsl_memory_preflight`: resolved for install/import/headless under user 24G policy
- `memory_below_official_recommended`: true
- `memory_user_accepted_24g_plus_swap`: true
- `training_allowed`: false

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[IsaacLab_Install_Log]] [[IsaacLab_Import_Test]] [[00_Project_Index]]

