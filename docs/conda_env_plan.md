# Conda Environment Plan

## Environment

- Name: `allgaits-igym-py38`
- Python: `3.8`
- Purpose: strict Isaac Gym Preview 4 feasibility and later Go1/legged_gym work.

## Draft Commands

P3.1 approval was granted on 2026-05-30 for the isolated Isaac Gym import/headless validation.

```bash
conda create -y -n allgaits-igym-py38 python=3.8
```

Result:

- `conda` was not on PATH in the non-interactive WSL shell.
- `/home/kaiwen/miniconda3/etc/profile.d/conda.sh` was sourced temporarily for this session only.
- `allgaits-igym-py38` was created successfully.
- Environment Python is `Python 3.8.20`.
- No shell startup files were modified.

## PyTorch/CUDA Strategy

- Select a PyTorch build compatible with Isaac Gym Preview 4 and current NVIDIA driver.
- Keep PyTorch inside `allgaits-igym-py38`.
- Do not alter system CUDA.
- Do not alter ROS2 Humble.

## Isaac Gym Python Package Strategy

- User supplies Isaac Gym Preview 4 local package.
- Extract only after approval to `$WORKSPACE_ROOT/external/isaacgym`.
- Install Python package only inside `allgaits-igym-py38`.
- Record all commands before execution.

P3.1 result:

- Local package hash matched the approved SHA256.
- Isaac Gym was extracted to `$WORKSPACE_ROOT/external/isaacgym`.
- `pip install -e "$ISAACGYM_PY_DIR"` completed inside `allgaits-igym-py38`.
- `import isaacgym` failed at the dynamic loader gate and headless testing was skipped.

## Environment Records

After approval and creation, record:

```bash
conda env export -n allgaits-igym-py38
pip freeze
nvidia-smi
python -c "import sys; print(sys.version)"
python -c "import isaacgym"
```

Outputs must go to `$WORKSPACE_ROOT/logs` and `$WORKSPACE_ROOT/reports`.

## Rollback

After approval, rollback command would be:

```bash
conda env remove -n allgaits-igym-py38
```

No rollback was performed. The environment is preserved for audit because it contains the failed import evidence.
