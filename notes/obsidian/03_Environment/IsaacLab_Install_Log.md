---
title: IsaacLab Install Log
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, isaaclab, install, blocker]
source: p4_isaaclab_preflight
status: install_completed_import_blocked
---

# IsaacLab Install Log

Isaac Lab / Isaac Sim package installation was attempted and completed inside `allgaits-isaaclab-py311`.

The previous P4 failure type is corrected to `blocked_by_wsl_memory_preflight` because installation had not started. P4.1 resolved that blocker only for install/import/headless under the user-approved 24G WSL policy.

Environment:

- WSL RAM: about 23.47 GiB
- Swap: about 64 GiB
- Official recommendation: 32 GB RAM or more
- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Torch: `2.7.0+cu128`

External repo state:

- `$WORKSPACE_ROOT/external/IsaacLab`
- tag `v2.3.2`
- commit `37ddf626871758333d6ed89cf64ad702aef127d0`

Install completed, but import failed on the NVIDIA Omniverse EULA prompt. See [[IsaacLab_Import_Test]].

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Import_Test]] [[Issue_20260530_2240_isaacsim_eula_import_gate]] [[00_Project_Index]]
