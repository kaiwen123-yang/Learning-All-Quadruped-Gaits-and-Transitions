# Learning All Quadruped Gaits And Transitions

This repository is the reproducibility workspace for "AllGaits: Learning All Quadruped Gaits and Transitions".

The current milestone is an educational minimal reproduction of:

- gait contact timing and phase-bias matrices,
- four-leg CPG rhythm generation,
- pattern formation from CPG states to foot trajectories,
- smoke-test plots and numerical outputs.

No Isaac Gym, Isaac Lab, or RL training was installed or started in the first stage.

P3.1 later created the approved isolated `allgaits-igym-py38` environment and installed the local Isaac Gym Preview 4 Python package. That gate is blocked at `import isaacgym`; no headless sample or training was run.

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
- Stage: P3.1 strict Isaac Gym import/headless gate
- Strict Isaac Gym reproduction: blocked at import
- Strict Isaac Gym feasibility plan: local package hash, extraction, conda env, and pip install succeeded; `import isaacgym` failed with a `libpython3.8.so.1.0` loader error
- Isaac Lab engineering port: not started
- Training: not started

## Paper Source

The local paper PDF is archived outside Git at:

`$WORKSPACE_ROOT/papers/2411.04787v1.pdf`

Verify it with:

```bash
python3 scripts/verify_paper_source.py
```
