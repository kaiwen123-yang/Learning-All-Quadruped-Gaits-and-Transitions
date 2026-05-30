---
title: PPO Training Setup
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, ppo, training, allgaits]
source: AllGaits Appendix C
status: deferred
---

# PPO Training Setup

The strict paper route uses Isaac Gym + PhysX, Unitree Go1, PPO, and 4096 parallel Go1 robots on a single RTX 3090 in the paper. Current local hardware differs and is tracked in [[WSL_Ubuntu22_CUDA_RTX5080]] and [[IsaacGym_Legacy_Risk]].

First-stage work does not train PPO. Installation and training require explicit approval and a separate Python 3.8 conda strategy in [[Conda_Environment_Strategy]].
