---
title: IsaacGym RTX5080 WSL22 Risk
created: 2026-05-30T17:40:00+08:00
updated: 2026-05-30T17:40:00+08:00
tags: [risk, rtx5080, wsl2, isaac-gym, allgaits]
source: docs/isaacgym_rtx5080_wsl22_risk.md
status: active
---

# IsaacGym RTX5080 WSL22 Risk

Current strict route risks:

- RTX 5080 Laptop GPU is newer than the legacy Isaac Gym stack.
- WSL2 Ubuntu 22.04 may expose headless/GPU pipeline issues.
- Current Python 3.10 is not the strict route target.
- WSL visible memory is about 15 GiB, risky for 4096 envs.
- `conda` path is uncertain in the audit shell.

Mitigation: [[IsaacGym_Feasibility_Plan]] and [[Conda_Environment_Strategy]].
