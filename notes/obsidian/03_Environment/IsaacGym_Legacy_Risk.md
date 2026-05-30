---
title: IsaacGym Legacy Risk
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [environment, isaac-gym, risk, allgaits]
source: source_code_survey
status: active
---

# IsaacGym Legacy Risk

Strict reproduction depends on legacy Isaac Gym + PhysX, while current hardware is RTX 5080 Laptop GPU on WSL2 Ubuntu 22.04. IsaacGymEnvs is archived/read-only, and legged_gym points users toward Isaac Lab.

Risk response:

- do not install during P0/P2,
- require user approval before setup,
- use Python 3.8 environment,
- validate import/headless/minimal sample,
- scale env counts gradually.

Related: [[Strict_vs_Port_Strategy]], [[WSL_Ubuntu22_CUDA_RTX5080]].
