---
title: Issue 20260531 0042 IsaacLab hid next dependency
created: 2026-05-31T00:42:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, issue, dependency]
source: p4_1_3_prettytable_repair_headless_go2_retry
status: open
---

# Issue 20260531 0042 IsaacLab hid next dependency

After `prettytable==3.3.0` was repaired, the official empty-scene headless command failed on:

```text
ModuleNotFoundError: No module named 'hid'
```

`hid` was not installed because it was outside the P4.1.3 allowlist. The next step must be a separate narrow dependency gate only after confirming the exact package requirement from local Isaac Lab metadata or official documentation.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]]
