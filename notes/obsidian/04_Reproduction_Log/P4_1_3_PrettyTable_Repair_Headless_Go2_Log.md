---
title: P4.1.3 PrettyTable Repair Headless Go2 Log
created: 2026-05-31T00:45:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, reproduction-log]
source: p4_1_3_prettytable_repair_headless_go2_retry
status: partial_blocked
---

# P4.1.3 PrettyTable Repair Headless Go2 Log

Installed package:

- `prettytable==3.3.0`

Not installed:

- `wcwidth`, because `0.7.0` was already present
- `packaging`, unchanged
- `psutil`, unchanged
- `hid`, because it was outside the approved allowlist

Gate results:

- Dependency audit: `prettytable` repaired; known `packaging`/`psutil` conflicts remain.
- Isaac Lab import: passed.
- Torch Blackwell smoke: passed on `torch 2.7.0+cu128`, CUDA `12.8`, capability `[12, 0]`.
- Empty scene headless: failed on `ModuleNotFoundError: No module named 'hid'`.
- Go2 URDF normalization: skipped.
- Go2 URDF import/USD smoke: skipped.

No training, long simulation, viewer, USD conversion, or real robot control was started.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]]
