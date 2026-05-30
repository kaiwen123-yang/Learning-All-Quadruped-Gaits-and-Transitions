---
title: P4.1 IsaacLab Install Headless Go2 Gate 24G Log
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, p4, isaaclab, go2, wsl, gate]
source: p4_1_integration_worker
status: failed_import_eula_gate
---

# P4.1 IsaacLab Install Headless Go2 Gate 24G Log

P4.1 proceeded under the user-approved 24G WSL policy:

- Previous WSL RAM: about 15 GiB.
- Current WSL RAM: about 23.47 GiB.
- Current swap: about 64 GiB.
- Official recommendation: 32 GB RAM or more.
- Training allowed: false.

Results:

- `allgaits-isaaclab-py311` created with Python 3.11.15.
- Isaac Sim 5.1.0 / Isaac Lab `v2.3.2` installed in the conda env.
- Torch installed as `2.7.0+cu128`.
- Metadata probe sees RTX 5080 capability `[12, 0]`.
- Isaac Lab import failed on NVIDIA Omniverse EULA prompt.
- Torch tensor smoke skipped after import failure.
- Empty-scene headless skipped.
- Go2 normalization and import/USD smoke skipped.

This is an engineering port gate, not a strict reproduction.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Install_Log]] [[IsaacLab_Import_Test]] [[IsaacLab_Torch_Blackwell_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Issue_20260530_2240_isaacsim_eula_import_gate]] [[00_Project_Index]]

