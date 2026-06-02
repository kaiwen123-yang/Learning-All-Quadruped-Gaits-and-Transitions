---
title: IsaacLab Wrapper Python Path
created: 2026-06-02
updated: 2026-06-02
tags: [allgaits, p6_4_3, isaaclab, pythonpath, pxr]
source: LONGRUN_P6_4_3_PXR_IMPORT_PATH_AND_RSL_RL_ENTRYPOINT_COMPATIBILITY_SAFE
status: wrapper_path_not_sufficient
---

# IsaacLab Wrapper Python Path

P6.4.3 compared `pxr` visibility across entry points:
- system Python: failed
- direct conda Python: failed
- `isaaclab.sh -p`: failed

`isaaclab.sh -p` selected the active conda Python and did not itself launch Isaac Sim or expose `pxr`.

Official RSL-RL `train.py` launches `AppLauncher` before importing task/config modules. This suggests a future bootstrap-path investigation, but P6.4.3 did not establish a passing config discovery wrapper.

Related: [[PXR_Dependency_Metadata_Audit]], [[P6_4_3_PXR_Import_RSL_RL_Entrypoint_Gate]].
