# Isaac Lab Import Test

Generated: 2026-05-30

## Status

`failed`

Failure type:

`isaacsim_eula_not_accepted_import_gate`

The import gate was attempted in `allgaits-isaaclab-py311` after Isaac Sim / Isaac Lab package installation completed. The process failed when importing Isaac Sim prompted for the NVIDIA Omniverse EULA in a noninteractive shell:

```text
Unable to bootstrap inner kit kernel: EOF when reading a line
Do you accept the EULA? (Yes/No):
```

No empty scene headless run, Go2 USD conversion, RL training, long simulation, or real robot control was started after this failure.

## Environment

- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Torch installed: `2.7.0+cu128`
- `torch.version.cuda`: `12.8`
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU
- Device capability: `[12, 0]`
- WSL RAM: about 23.47 GiB
- Swap: about 64 GiB
- `memory_below_official_recommended=true`
- `memory_user_accepted_24g_plus_swap=true`
- `training_allowed=false`

## Reports

- `$WORKSPACE_ROOT/logs/isaaclab_import_test_24g.log`
- `$WORKSPACE_ROOT/reports/isaaclab_import_test_24g.json`

## Next Gate

Resolve the NVIDIA Omniverse EULA acceptance gate using explicit user acceptance or an official documented noninteractive mechanism. Do not run empty-scene or Go2 import smoke until the import test passes.

