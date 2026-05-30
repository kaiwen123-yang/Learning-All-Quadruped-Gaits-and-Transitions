---
title: IsaacLab Import Test
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, isaaclab, isaacsim, import, eula]
source: p4_1_isaaclab_import_gate
status: failed_eula_prompt
---

# IsaacLab Import Test

The P4.1 import test failed after installation because importing Isaac Sim prompted for NVIDIA Omniverse EULA acceptance in a noninteractive shell.

```text
Unable to bootstrap inner kit kernel: EOF when reading a line
Do you accept the EULA? (Yes/No):
```

The chain stopped here. Empty-scene headless, Go2 USD conversion, RL training, long simulation, and real robot control were not started.

Environment metadata:

- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Torch installed: `2.7.0+cu128`
- `torch.version.cuda`: `12.8`
- GPU: RTX 5080 Laptop GPU, capability `[12, 0]`

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]] [[WSL_Memory_Recheck_24G]] [[IsaacLab_Install_Log]] [[IsaacLab_Torch_Blackwell_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Issue_20260530_2240_isaacsim_eula_import_gate]] [[00_Project_Index]]

