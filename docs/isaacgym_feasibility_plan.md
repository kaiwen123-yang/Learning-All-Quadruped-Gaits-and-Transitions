# Isaac Gym Feasibility Plan

## A. Strict Isaac Gym Route

Goal: stay as close as possible to the paper stack:

- Isaac Gym Preview 4 + PhysX
- Unitree Go1
- PPO
- AllGaits CPG action interface \(a=[\mu,\omega]\in\mathbb{R}^{8}\)
- gait coupling matrix
- pattern formation
- paper reward, domain randomization, and evaluation

Required environment plan:

- Conda env name: `allgaits-igym-py38`
- Python: `3.8`
- Do not use system Python 3.10 for strict route.
- Do not modify ROS2 Humble.
- Do not modify system CUDA.
- Isaac Gym Preview 4 must be manually provided by the user or explicitly approved for handling.
- Isaac Gym package and extracted SDK must not be committed.
- Recommended extraction target after approval: `$WORKSPACE_ROOT/external/isaacgym`

Validation gates:

1. Import validation only: `import isaacgym`.
2. Headless official sample validation.
3. Go1 / legged_gym integration only after Isaac Gym is stable.
4. Small-scale training smoke only after Go1 integration.
5. Start with 128/256 envs; do not start at 4096 envs.

## B. Isaac Lab Engineering Port Route

Isaac Lab is a fallback, not a strict reproduction. It must never be presented as strict Isaac Gym reproduction.

If used, it must replicate:

- CPG action interface
- gait coupling matrix
- pattern formation
- observation space
- reward terms
- domain randomization
- evaluation protocol

Every simulator/API/asset difference must be recorded.

## C. Educational Minimal Reproduction Route

Already completed:

- gait matrix
- CPG oscillator
- pattern formation
- plot scripts
- smoke scripts
- tests

This route is the mathematical base for strict or port work.

## D. Risk List

- Isaac Gym is legacy/deprecated.
- Ubuntu 22.04 compatibility risk.
- RTX 5080 new architecture compatibility risk.
- WSL2 graphics/headless/driver risk.
- Current Python 3.10 is not appropriate for strict legacy route.
- `conda` availability is uncertain: raw audit output showed `conda: command not found`.
- WSL visible memory around 15 GiB is risky for 4096 envs.
- Paper RTX 3090 4096 env result cannot be copied directly.
- Isaac Gym license/download path requires user confirmation.
- Isaac Lab port must not be mislabeled as strict reproduction.
