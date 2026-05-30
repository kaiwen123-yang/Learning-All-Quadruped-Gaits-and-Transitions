# Learning All Quadruped Gaits And Transitions

This repository is the reproducibility workspace for "AllGaits: Learning All Quadruped Gaits and Transitions".

The current milestone is an educational minimal reproduction of:

- gait contact timing and phase-bias matrices,
- four-leg CPG rhythm generation,
- pattern formation from CPG states to foot trajectories,
- smoke-test plots and numerical outputs.

No Isaac Gym, Isaac Lab, or RL training was installed or started in the first stage.

P3.1 later created the approved isolated `allgaits-igym-py38` environment and installed the local Isaac Gym Preview 4 Python package. P3.1.1 proved the import failure can be fixed with command-scoped `LD_LIBRARY_PATH`, but the strict route is now blocked because PyTorch CUDA cannot execute a minimal kernel on RTX 5080 `sm_120`. No headless sample or training was run.

## Paths

```bash
REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
WORKSPACE_ROOT=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
OBSIDIAN_VAULT_DIR=$WORKSPACE_ROOT/notes/obsidian
```

Version-controlled code stays in `REPO_ROOT`. Generated outputs, logs, figures, checkpoints, videos, reports, local papers, and the primary Obsidian vault stay in `WORKSPACE_ROOT`.

## First-Stage Commands

```bash
cd /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
scripts/bootstrap_workspace.sh
scripts/env_check.sh
python3 -m pytest
python scripts/plot_gait_timings.py
python scripts/smoke_cpg.py
scripts/sync_workspace.sh
```

## Current Status

- Branch: `repro/isaacgym-py38-import-headless`
- Stage: P3.1.1 strict Isaac Gym closure gate
- Strict Isaac Gym reproduction: blocked on RTX 5080 `sm_120`
- Strict Isaac Gym feasibility plan: local package hash, extraction, conda env, pip install, and loader-path import succeeded; minimal Torch CUDA kernel failed with `no kernel image is available for execution on the device`
- Isaac Lab engineering port: not started
- Training: not started

## Paper Source

The local paper PDF is archived outside Git at:

`$WORKSPACE_ROOT/papers/2411.04787v1.pdf`

Verify it with:

```bash
python3 scripts/verify_paper_source.py
```
