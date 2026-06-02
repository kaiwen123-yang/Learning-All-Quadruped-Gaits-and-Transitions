---
title: PXR Dependency Metadata Audit
created: 2026-06-02
updated: 2026-06-02
tags: [allgaits, p6_4_3, pxr, isaacsim, dependency]
source: LONGRUN_P6_4_3_PXR_IMPORT_PATH_AND_RSL_RL_ENTRYPOINT_COMPATIBILITY_SAFE
status: provider_not_confirmed
---

# PXR Dependency Metadata Audit

Local metadata did not confirm a standalone provider for `pxr`.

Evidence summary:
- `pxr` is imported by official Isaac Lab modules.
- `isaacsim==5.1.0.0`, `isaacsim-core==5.1.0.0`, `isaacsim-rl==5.1.0.0`, and `isaacsim-kernel==5.1.0.0` are installed.
- `pip show pxr usd-core openusd usd-python` did not find installed packages.
- No local setup/requirements metadata authorized installing `pxr`, `usd-core`, `openusd`, or `usd-python`.

Decision:
- safe_install_allowed: false
- install_performed: false
- next_gate: local Isaac Sim pxr provider or AppLauncher bootstrap path investigation

Related: [[IsaacLab_Wrapper_Python_Path]], [[RSL_RL_Config_Discovery_Smoke]].
