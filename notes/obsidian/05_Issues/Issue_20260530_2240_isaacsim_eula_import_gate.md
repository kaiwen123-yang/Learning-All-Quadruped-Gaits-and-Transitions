---
title: Issue 20260530 2240 IsaacSim EULA Import Gate
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, issue, isaacsim, eula, isaaclab]
source: p4_1_isaaclab_import_gate
status: open
---

# Issue 20260530 2240 IsaacSim EULA Import Gate

Isaac Sim / Isaac Lab import prompts for NVIDIA Omniverse EULA acceptance in a noninteractive shell.

```text
Unable to bootstrap inner kit kernel: EOF when reading a line
Do you accept the EULA? (Yes/No):
```

Impact: P4.1 stopped after install/import. Empty-scene headless, Go2 normalization, Go2 import/USD conversion, RL training, long simulation, and real robot control were not started.

Resolution needed: explicit user acceptance or an official documented noninteractive mechanism. Do not bypass this automatically.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[IsaacLab_Import_Test]] [[IsaacLab_Install_Log]] [[00_Project_Index]]

