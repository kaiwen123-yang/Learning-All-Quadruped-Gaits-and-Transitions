---
title: IsaacLab Resolver Conflicts
created: 2026-05-31T00:45:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, pip, resolver]
source: p4_1_3_prettytable_repair_headless_go2_retry
status: documented_not_repaired
---

# IsaacLab Resolver Conflicts

`pip check` still reports known conflicts:

```text
isaaclab-rl 0.4.7 has requirement packaging<24, but you have packaging 26.2.
isaacsim-core 5.1.0.0 has requirement packaging==23.0, but you have packaging 26.2.
isaacsim-kernel 5.1.0.0 has requirement psutil==5.9.8, but you have psutil 7.2.2.
```

P4.1.3 did not modify `packaging` or `psutil`.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]]
