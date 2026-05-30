---
title: IsaacLab Import Test
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, isaacsim, import, eula]
source: p4_1_2_dependency_repair_headless_go2
status: passed
---

# IsaacLab Import Test

Import still passes after P4.1.2 dependency repair and P4.1.3 `prettytable==3.3.0` repair.

- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Isaac Lab: `v2.3.2`, commit `37ddf626871758333d6ed89cf64ad702aef127d0`
- Torch: `2.7.0+cu128`
- CUDA: `12.8`
- GPU capability: `[12, 0]`

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]] [[00_Project_Index]] [[IsaacLab_Torch_Blackwell_Test]]
