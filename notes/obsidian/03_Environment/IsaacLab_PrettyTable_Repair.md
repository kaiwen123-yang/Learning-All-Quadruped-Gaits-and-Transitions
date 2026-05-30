---
title: IsaacLab PrettyTable Repair
created: 2026-05-31T00:45:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, dependency, prettytable]
source: p4_1_3_prettytable_repair_headless_go2_retry
status: repaired
---

# IsaacLab PrettyTable Repair

P4.1.3 installed only `prettytable==3.3.0` inside `allgaits-isaaclab-py311`.

`wcwidth` was already present as `0.7.0`, so it was not installed this round.

After repair:

- Isaac Lab import: passed
- Torch Blackwell smoke: passed
- Empty-scene headless: failed on missing `hid`
- Go2 normalization/import: skipped

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]]
