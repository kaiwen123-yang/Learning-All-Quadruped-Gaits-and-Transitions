# Isaac Lab Torch Blackwell Test

Generated: 2026-05-30

## Status

`passed`

After the EULA import gate passed, P4.1.1 ran the minimal CUDA tensor operation in `allgaits-isaaclab-py311`. P4.1.2 rechecked the same operation after `flatdict` / `gymnasium` repair, and P4.1.3 rechecked it after `prettytable==3.3.0`:

```python
torch.ones((8,), device="cuda") + 1
torch.cuda.synchronize()
```

## Result

- Torch: `2.7.0+cu128`
- `torch.version.cuda`: `12.8`
- `torch.cuda.is_available()`: `True`
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU
- Device capability: `[12, 0]`
- Result tensor: eight `2.0` values
- Failure type: `None`

Reports:

- `$WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_eula_retry.json`
- `$WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_after_dependency_repair.json`
- `$WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_after_prettytable_repair.json`
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_eula_retry.log`
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_after_dependency_repair.log`
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_after_prettytable_repair.log`

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

- Torch Blackwell smoke passed: `torch==2.7.0+cu128`, CUDA `12.8`, available `true`, capability `[12, 0]`.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
