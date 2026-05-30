# Isaac Gym Failure Decision Tree

Generated: 2026-05-30T19:50:00+08:00

## P3.1 Gate Order

1. Verify local Isaac Gym package exists.
2. Verify SHA256 hash.
3. Verify conda can be used without editing shell startup files.
4. Create or reuse `allgaits-igym-py38` only if it is Python 3.8.
5. Extract the local package under `WORKSPACE_ROOT/external/isaacgym`.
6. Install `isaacgym` editable only inside `allgaits-igym-py38`.
7. Run `scripts/test_isaacgym_import.py`.
8. Run one official headless sample only if import succeeds.

## Failure Classes

- `package_missing`: archive is absent.
- `package_hash_mismatch`: archive hash differs from the approved value.
- `conda_missing`: conda cannot be used even after temporary local sourcing.
- `conda_env_failed`: Python 3.8 environment cannot be created or reused safely.
- `pip_install_failed`: editable Isaac Gym Python install fails.
- `import_failed`: `import isaacgym` or `import isaacgym.gymapi` fails.
- `physx_gpu_failed`: import succeeds but PhysX GPU initialization fails.
- `sm120_blackwell_failed`: RTX 5080 / `sm_120` CUDA architecture failure blocks execution.
- `headless_sample_failed`: official headless sample fails after import succeeds.
- `unknown`: failure does not match known signatures.

## Current P3.1 Decision

Current class: `import_failed`.

Primary observed blocker:

```text
ImportError: libpython3.8.so.1.0: cannot open shared object file: No such file or directory
```

Secondary observed risk:

```text
CUDA capability sm_120 is not compatible with the current PyTorch installation.
```

## Next Decision

Do not run headless samples or Go1 integration until the import gate is explicitly re-opened. A future approved strict-route retry could test a local, non-persistent loader-path workaround such as setting `LD_LIBRARY_PATH` only for the conda process, but this P3.1 run stopped at the requested import-failure boundary.

## P3.1.1 Closure Decision

Current class: `torch_sm120_failed`.

The P3.1 `libpython3.8.so.1.0` failure was closed as a command-scoped loader-path issue:

```text
LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}" python scripts/test_isaacgym_import_ldpath.py
```

Result:

- `import isaacgym`: pass
- `import isaacgym.gymapi`: pass
- `LD_PRELOAD`: not used

The next gate failed:

```text
RuntimeError: CUDA error: no kernel image is available for execution on the device
```

Decision case: Case B. Strict Isaac Gym route is `blocked_on_torch_sm120`. Do not run official headless samples or Go1 integration.
