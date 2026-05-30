---
title: WSL Ubuntu22 CUDA RTX5080
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [environment, wsl, cuda, rtx5080, allgaits]
source: docs/environment_audit.md
status: active
---

# WSL Ubuntu22 CUDA RTX5080

Audit summary:

- WSL: Ubuntu 22.04.5 LTS.
- GPU visible through `nvidia-smi`.
- Conda available.
- Current audit Python: 3.10.12.
- WSL visible memory: about 15 GiB total.

This environment is suitable for first-stage [[CPG_Rhythm_Generation]] and [[Pattern_Formation]] tests. It is not yet validated for strict Isaac Gym. See [[IsaacGym_Legacy_Risk]], [[IsaacLab_Port_Risk]], and [[Conda_Environment_Strategy]].
