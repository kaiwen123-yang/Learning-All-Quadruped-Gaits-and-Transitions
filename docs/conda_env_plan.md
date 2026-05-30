# Conda Environment Plan

## Environment

- Name: `allgaits-igym-py38`
- Python: `3.8`
- Purpose: strict Isaac Gym Preview 4 feasibility and later Go1/legged_gym work.

## Draft Commands

Do not execute before user approval:

```bash
conda create -n allgaits-igym-py38 python=3.8
conda activate allgaits-igym-py38
```

If `conda` is not on PATH, locate the conda/micromamba executable first. Do not edit shell startup files without approval.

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

No rollback is needed for this longtask because no environment was created.
