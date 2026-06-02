---
title: Warp Dependency Metadata Audit
created: 2026-06-02
updated: 2026-06-02
tags: [allgaits, p6_4_2, warp, dependency-audit, isaaclab]
source: LONGRUN_P6_4_2_WARP_IMPORT_AND_RSL_RL_CONFIG_COMPATIBILITY_SAFE
status: installed
---

# Warp Dependency Metadata Audit

Local Isaac Lab metadata confirmed NVIDIA Warp as the provider for Python module `warp` through package `warp-lang`.

Evidence includes:
- `source/isaaclab/setup.py`: `warp-lang`
- `source/isaaclab/isaaclab.egg-info/requires.txt`: `warp-lang`
- `source/isaaclab/isaaclab.egg-info/PKG-INFO`: `Requires-Dist: warp-lang`
- `docs/requirements.txt`: `warp-lang`
- Isaac Lab source imports `warp as wp` in `isaaclab/utils/array.py`.

Installed: `warp-lang==1.14.0` inside `allgaits-isaaclab-py311` only.

No `pip install -U`, no [[IsaacLab_Resolver_Conflicts]] repair, no `packaging` repair, and no `psutil` repair occurred.

Related: [[RSL_RL_Config_Discovery_Smoke]], [[P6_4_2_Warp_Import_RSL_RL_Config_Gate]], [[No_Training_Boundary]].
