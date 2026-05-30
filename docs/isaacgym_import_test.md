# Isaac Gym Import Test

Generated: 2026-05-30T19:50:00+08:00

## Command

```bash
conda run -n allgaits-igym-py38 python scripts/test_isaacgym_import.py
```

## Result

Status: failed.

Failure type: `import_failed`.

`import isaacgym` failed while loading the Isaac Gym Python 3.8 binding:

```text
ImportError: libpython3.8.so.1.0: cannot open shared object file: No such file or directory
```

The conda environment contains `/home/kaiwen/miniconda3/envs/allgaits-igym-py38/lib/libpython3.8.so.1.0`, but the dynamic loader did not find it during `conda run`. This run stopped at the import gate as required; no local `LD_LIBRARY_PATH` workaround was attempted in this round.

## Torch/GPU Evidence

- Python executable: `/home/kaiwen/miniconda3/envs/allgaits-igym-py38/bin/python`
- Python: `3.8.20`
- Torch imported: yes
- Torch version: `2.4.1+cu121`
- `torch.cuda.is_available()`: `true`
- `torch.version.cuda`: `12.1`
- GPU name: `NVIDIA GeForce RTX 5080 Laptop GPU`

PyTorch also emitted a compatibility warning:

```text
NVIDIA GeForce RTX 5080 Laptop GPU with CUDA capability sm_120 is not compatible with the current PyTorch installation.
The current PyTorch install supports CUDA capabilities sm_50 sm_60 sm_70 sm_75 sm_80 sm_86 sm_90.
```

## Evidence Files

- `$WORKSPACE_ROOT/reports/isaacgym_import_test.json`
- `$WORKSPACE_ROOT/logs/isaacgym_import_test.log`
- Obsidian issue: `05_Issues/Issue_20260530_1945_isaacgym_import_libpython.md`

