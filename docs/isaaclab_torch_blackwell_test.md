# Isaac Lab Torch Blackwell Test

Generated: 2026-05-30

## Status

`passed`

After the EULA import gate passed, P4.1.1 ran the minimal CUDA tensor operation in `allgaits-isaaclab-py311`. P4.1.2 rechecked the same operation after dependency repair:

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
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_eula_retry.log`
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_after_dependency_repair.log`
