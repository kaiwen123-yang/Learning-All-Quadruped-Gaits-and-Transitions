# Learning All Quadruped Gaits And Transitions

This repository is the reproducibility workspace for "AllGaits: Learning All Quadruped Gaits and Transitions".

The current milestone is an educational minimal reproduction of:

- gait contact timing and phase-bias matrices,
- four-leg CPG rhythm generation,
- pattern formation from CPG states to foot trajectories,
- smoke-test plots and numerical outputs.

No Isaac Gym, Isaac Lab, or RL training was installed or started in the first stage.

P3.1 later created the approved isolated `allgaits-igym-py38` environment and installed the local Isaac Gym Preview 4 Python package. P3.1.1 proved the import failure can be fixed with command-scoped `LD_LIBRARY_PATH`, but the strict route is now blocked because PyTorch CUDA cannot execute a minimal kernel on RTX 5080 `sm_120`. No headless sample or training was run.

P4 switches to the approved Isaac Lab engineering port route. This is not a strict reproduction. The target is Isaac Lab `v2.3.2` / Isaac Sim 5.x / Python 3.11 with a Go2 URDF asset gate. In this round, Go2 asset and mapping audits passed, but Isaac Lab installation was stopped before environment creation because WSL exposes about 15 GiB RAM while official Isaac Sim 5.1 requirements list 32 GB minimum RAM.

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

- Branch: `repro/isaaclab-go2-port-asset-gate`
- Stage: P4 Isaac Lab engineering port asset gate
- Strict Isaac Gym reproduction: blocked on RTX 5080 `sm_120`
- Strict Isaac Gym feasibility plan: local package hash, extraction, conda env, pip install, and loader-path import succeeded; minimal Torch CUDA kernel failed with `no kernel image is available for execution on the device`
- P3.2 Go1/legged_gym strict integration: cancelled/no-go
- Isaac Lab engineering port: in progress, blocked before install by WSL memory below official Isaac Sim minimum
- Go2 URDF asset audit: done
- Go2 leg mapping: done, `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`
- Training: not started

## Paper Source

The local paper PDF is archived outside Git at:

`$WORKSPACE_ROOT/papers/2411.04787v1.pdf`

Verify it with:

```bash
python3 scripts/verify_paper_source.py
```
