# Isaac Gym Torch SM120 Smoke Test

Generated: 2026-05-30T20:35:00+08:00

## Purpose

After `LD_LIBRARY_PATH` fixed the Isaac Gym import gate, P3.1.1 tested whether the already installed PyTorch wheel could execute a minimal CUDA tensor kernel on RTX 5080.

## Command

```bash
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-igym-py38
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}"
python scripts/test_torch_cuda_smoke.py
```

The script executed only:

```python
x = torch.ones((8,), device="cuda")
y = x + 1
torch.cuda.synchronize()
```

No training, benchmark loop, Isaac Gym simulation, viewer, or headless sample was run.

## Result

- Torch: `2.4.1+cu121`
- `torch.version.cuda`: `12.1`
- `torch.cuda.is_available()`: true
- GPU: `NVIDIA GeForce RTX 5080 Laptop GPU`
- Capability: `[12, 0]`
- Minimal CUDA kernel: failed

Error:

```text
RuntimeError: CUDA error: no kernel image is available for execution on the device
```

PyTorch also warned:

```text
NVIDIA GeForce RTX 5080 Laptop GPU with CUDA capability sm_120 is not compatible with the current PyTorch installation.
```

## Decision

Failure type: `torch_sm120_failed`.

The strict Isaac Gym route is blocked before any official headless sample because the baseline PyTorch CUDA stack cannot execute a minimal kernel on RTX 5080 `sm_120`.

Evidence:

- `$WORKSPACE_ROOT/logs/torch_cuda_sm120_smoke.log`
- `$WORKSPACE_ROOT/reports/torch_cuda_sm120_smoke.json`

