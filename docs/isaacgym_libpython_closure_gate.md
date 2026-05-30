# Isaac Gym Libpython Closure Gate

Generated: 2026-05-30T20:35:00+08:00

## Purpose

P3.1 failed at `import isaacgym` because `gym_38.so` could not resolve `libpython3.8.so.1.0`. P3.1.1 tested whether this was only a command-scoped dynamic loader path issue.

## Findings

- Conda env: `allgaits-igym-py38`
- Python: `3.8.20`
- `CONDA_PREFIX`: `/home/kaiwen/miniconda3/envs/allgaits-igym-py38`
- Libpython exists: `/home/kaiwen/miniconda3/envs/allgaits-igym-py38/lib/libpython3.8.so.1.0`
- Isaac Gym binding: `$WORKSPACE_ROOT/external/isaacgym/isaacgym/python/isaacgym/_bindings/linux-x86_64/gym_38.so`
- `ldd gym_38.so` before the closure gate showed:

```text
libpython3.8.so.1.0 => not found
```

## Closure Test

Command-scoped loader path:

```bash
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}"
python scripts/test_isaacgym_import_ldpath.py
```

Result:

- `import isaacgym`: pass
- `import isaacgym.gymapi`: pass
- `LD_PRELOAD`: not used
- `import_fixed_by_ld_library_path`: true

## Decision

The P3.1 `libpython3.8.so.1.0` error is closed as a runtime loader path issue. It is not the final strict-route blocker.

The closure gate then advanced to the PyTorch CUDA smoke test, which failed on RTX 5080 `sm_120`.

Evidence:

- `$WORKSPACE_ROOT/logs/isaacgym_libpython_audit.log`
- `$WORKSPACE_ROOT/logs/isaacgym_gym38_ldd.log`
- `$WORKSPACE_ROOT/logs/isaacgym_import_ldpath_test.log`
- `$WORKSPACE_ROOT/reports/isaacgym_libpython_audit.json`
- `$WORKSPACE_ROOT/reports/isaacgym_import_ldpath_test.json`

