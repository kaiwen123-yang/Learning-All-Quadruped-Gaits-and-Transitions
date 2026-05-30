# Isaac Lab Install Log

Generated: 2026-05-30

## Status

`blocked_before_install`

No conda environment was created and no Isaac Lab / Isaac Sim Python package was installed in this round.

## Reason

The safe target is Isaac Lab `v2.3.2` on Isaac Sim 5.x with Python 3.11 and PyTorch `2.7.0+cu128`. Local preflight found WSL-visible memory of about 15 GiB, while official Isaac Sim 5.1 requirements list 32 GB RAM minimum.

Per the P4 gate rules, Integration Worker stopped before install and recorded the blocker.

## Local Evidence

- Conda available: `conda 26.1.1`.
- Existing envs: `base`, `allgaits-igym-py38`, `env_isaaclab`.
- Requested env `allgaits-isaaclab-py311`: not created.
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU.
- Driver: 592.01.
- CUDA reported by `nvidia-smi`: 13.1.
- WSL RAM: 15 GiB.
- Swap: 32 GiB.
- Workspace free space: about 115 GB.

Logs:

- `$WORKSPACE_ROOT/logs/isaaclab_preflight.log`
- `$WORKSPACE_ROOT/logs/conda_create_allgaits_isaaclab_py311.log`
- `$WORKSPACE_ROOT/logs/isaaclab_repo_setup.log`

## External Repo

The official IsaacLab repository was cloned under:

`$WORKSPACE_ROOT/external/IsaacLab`

Checked out tag:

`v2.3.2` at commit `37ddf62`

The external repository is ignored and must not be committed into this project.
