# P6.1 Task Registration Boundary

## 2026-05-31 status

The P6.1 task registration work is static only. Normal pytest must not launch
Isaac Sim, import `AppLauncher`, create `SimulationContext`, call `gym.make`,
parse Isaac Lab env configs, instantiate RL wrappers, or start training.

The local task id `AllGaits-Go2-Smoke-v0` is a project smoke id and is not an
official Isaac Lab task.
