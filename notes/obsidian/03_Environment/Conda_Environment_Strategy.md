---
title: Conda Environment Strategy
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [environment, conda, allgaits]
source: environment_audit
status: deferred
---

# Conda Environment Strategy

P0/P1/P1.2 do not install anything. For [[Strict_IsaacGym_Reproduction_Route]], create a separate Python 3.8 conda environment only after user approval.

- Planned env: `allgaits-igym-py38`
- Current risk: `conda` may not be on PATH in the audit shell.
- Do not modify ROS2 Humble.
- Do not modify system CUDA.
- Rollback after approval: `conda env remove -n allgaits-igym-py38`.

Related: [[IsaacGym_Feasibility_Plan]], [[IsaacGym_RTX5080_WSL22_Risk]], [[PPO_Training_Setup]], [[Source_Code_Survey]].
