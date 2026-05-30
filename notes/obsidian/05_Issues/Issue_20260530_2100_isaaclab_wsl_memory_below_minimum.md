---
title: Issue 20260530 2100 IsaacLab WSL Memory Below Minimum
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [issue, isaaclab, wsl, memory]
source: p4_isaaclab_preflight
status: open
---

# Issue 20260530 2100 IsaacLab WSL Memory Below Minimum

WSL exposes about 15 GiB RAM. Official Isaac Sim 5.1 requirements list 32 GB minimum RAM. P4 stopped before creating `allgaits-isaaclab-py311` or installing Isaac Lab / Isaac Sim.

Resolution options: raise WSL memory to at least 32 GB, or explicitly approve an unsupported-risk install/headless attempt.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacLab_Install_Log]] [[IsaacLab_Empty_Scene_Headless_Test]]
