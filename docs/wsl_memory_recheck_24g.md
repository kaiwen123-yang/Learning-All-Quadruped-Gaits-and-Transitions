# WSL Memory Recheck 24G

Generated: 2026-05-30

## Status

`passed_for_install_import_headless_only`

Previous P4 preflight saw about 15 GiB WSL-visible RAM. After the user updated `%UserProfile%\.wslconfig` and restarted WSL, the P4.1 recheck observed:

- WSL visible RAM: about 23.47 GiB (`MemTotal: 24606868 kB`).
- Swap: about 64 GiB.
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU, 16 GB class VRAM.

Official Isaac Lab / Isaac Sim guidance still recommends 32 GB RAM or more. The user deliberately accepted 24 GB WSL RAM plus 64 GB swap to avoid letting WSL occupy the full 32 GB physical memory.

## Gate Policy

User-approved P4.1 practical gate:

- WSL visible RAM >= 22 GiB.
- Swap >= 32 GiB.
- GPU VRAM >= 16 GB.

Current result satisfies this practical gate, but only for:

- Isaac Lab install.
- Isaac Lab import test.
- Torch CUDA Blackwell smoke metadata/gate.
- Empty scene headless smoke.
- Go2 URDF normalization/import smoke after empty scene passes.

It does not permit:

- RL training.
- 128/256/4096 environment training.
- Long simulation.
- Paper experiment reproduction.
- Real robot deployment or control.

Policy fields:

- `memory_below_official_recommended=true`
- `memory_user_accepted_24g_plus_swap=true`
- `training_allowed=false`

## Correction

The previous P4 wording `isaaclab_install_failed` was too strong because installation had not started. The corrected failure type is:

`blocked_by_wsl_memory_preflight`

For P4.1, this blocker is:

`resolved_for_install_import_headless_under_user_24g_policy`

Raw log: `$WORKSPACE_ROOT/logs/wsl_memory_recheck_24g.log`

