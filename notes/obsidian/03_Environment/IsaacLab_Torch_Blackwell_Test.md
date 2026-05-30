---
title: IsaacLab Torch Blackwell Test
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, isaaclab, torch, blackwell, sm120]
source: p4_torch_cuda_gate
status: skipped_import_gate_failed
---

# IsaacLab Torch Blackwell Test

The Isaac Lab torch CUDA tensor smoke test was skipped because Isaac Lab import failed on the NVIDIA Omniverse EULA prompt.

Metadata-only probe:

- Python: `3.11.15`
- Torch: `2.7.0+cu128`
- `torch.version.cuda`: `12.8`
- `torch.cuda.is_available()`: `True`
- RTX 5080 capability: `[12, 0]`

This does not count as a passed tensor smoke because the import gate failed first.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Import_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[00_Project_Index]]
