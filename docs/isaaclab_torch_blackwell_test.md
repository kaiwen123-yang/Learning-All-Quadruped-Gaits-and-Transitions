# Isaac Lab Torch Blackwell Test

Generated: 2026-05-30

## Status

`skipped_due_to_isaaclab_import_gate`

The P4.1 chain stopped after Isaac Lab import failed on the NVIDIA Omniverse EULA prompt. The CUDA tensor operation:

```python
torch.ones((8,), device="cuda") + 1
```

was not run in this chain.

## Metadata Probe

A metadata-only torch probe confirmed the installed environment shape:

- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Torch: `2.7.0+cu128`
- `torch.version.cuda`: `12.8`
- `torch.cuda.is_available()`: `True`
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU
- Device capability: `(12, 0)`

This is not counted as a passed Blackwell tensor smoke because the import gate failed first.

## Reports

- `$WORKSPACE_ROOT/reports/isaaclab_torch_cuda_smoke_24g.json`
- `$WORKSPACE_ROOT/logs/isaaclab_torch_cuda_smoke_24g.log`

