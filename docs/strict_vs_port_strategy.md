# Strict Vs Port Strategy

## P4.3 Route Status

The strict Isaac Gym route remains `blocked_on_torch_sm120`. The Isaac Lab route remains an engineering port, not strict reproduction. P4.3 passed the Go2 asset gate only under CPU-only parent/child isolation: official URDF conversion, USD spawn, CPU reset, and one CPU step completed. GPU reset and clean close remain unresolved.

## A. Strict Isaac Gym Reproduction

Strict reproduction aims to follow the paper stack:

- Isaac Gym + PhysX
- Unitree Go1
- PPO
- action interface \(a=[\mu,\omega]\in\mathbb{R}^{8}\)
- gait coupling matrices for the 9 Fig. 3 contact timings
- pattern formation with \(h\), \(g_c\), \(g_p\), \(x_{\mathrm{off}}\), \(d_{\mathrm{step}}\)
- paper-style reward, randomization, push disturbances, and evaluation

Environment gate:

1. Create a separate Python 3.8 conda environment only after approval.
2. Install Isaac Gym Preview 4 only after approval.
3. Validate `import isaacgym`.
4. Run a headless sample.
5. Run small env-count smoke tests at 128, 256, and 512.
6. Consider 1024, 2048, and 4096 only after memory and stability checks.

Known risks:

- Current audit Python is 3.10.12, not the intended strict Isaac Gym Python.
- Earlier WSL memory was about 15 GiB visible; after the P4.1 recheck, WSL exposes about 23.47 GiB RAM plus 64 GiB swap. This is still below the official Isaac Lab / Isaac Sim 32 GB recommendation and does not permit training.
- RTX 5080 Laptop GPU, Ubuntu 22.04, WSL2, and legacy Isaac Gym may expose driver/runtime compatibility problems.
- IsaacGymEnvs is now archived on GitHub as of 2026-04-14 and read-only: <https://github.com/isaac-sim/IsaacGymEnvs>.

Detailed current plan: `docs/isaacgym_feasibility_plan.md`, `docs/isaacgym_dependency_matrix.md`, and `docs/conda_env_plan.md`.

## B. Isaac Lab Engineering Port

Isaac Lab is now the explicitly approved engineering port route. It is not a strict reproduction because simulator, APIs, assets, and training tasks differ from the paper. Isaac Lab is a GPU-accelerated robot-learning framework built on Isaac Sim and supports RL workflows and many robot models: <https://github.com/isaac-sim/IsaacLab>.

P4 target:

- Isaac Lab `v2.3.2`, commit `37ddf62`
- Isaac Sim 5.x
- Python 3.11
- PyTorch `2.7.0+cu128`
- user-provided Go2 URDF asset

Current P4 status:

- Go2 asset audit: done
- Go2 leg mapping: done
- Isaac Lab install: completed in `allgaits-isaaclab-py311` under the user-approved 24G policy
- Isaac Lab import: passed after user EULA acceptance with temporary `OMNI_KIT_ACCEPT_EULA=YES`
- Torch Blackwell smoke: passed on `torch 2.7.0+cu128` / CUDA `12.8`
- Dependency repair: `flatdict==4.0.1`, `gymnasium==1.2.1`, and `prettytable==3.3.0` installed through narrow approved gates; `flatdict` required approved fallback
- Isaac Lab empty-scene headless: now blocked by missing `hid`
- Go2 URDF normalization/import: skipped until empty-scene headless passes

Port obligations:

- preserve the AllGaits CPG action interface,
- preserve gait coupling and phase timing semantics,
- preserve pattern formation parameters,
- rebuild reward and evaluation protocols,
- document every deviation from the strict paper stack.

Route-specific note: `notes/obsidian/02_Method/IsaacLab_Engineering_Port_Route.md`.

## C. Educational Minimal Reproduction

This is the active route. It does not use Isaac Gym, Isaac Lab, RL training, Go1 IK, or physical deployment. It verifies:

- `paths.py` output routing,
- phase-bias matrix construction,
- CPG integration,
- pattern formation,
- smoke plots,
- tests and documentation sync.

This route is the mathematical base for both strict and port routes.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

- Strict Isaac Gym remains blocked on `sm_120`; Isaac Lab + Go2 remains an engineering port and must not be described as strict reproduction.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Route Status

Strict Isaac Gym remains `blocked_on_torch_sm120`. The Isaac Lab route remains an engineering port, not strict reproduction.

The P4.1.5 finite empty-scene shutdown check failed with `finite_empty_scene_timeout`; therefore Go2 normalization/import, P5 task skeleton, and any P6 smoke remain skipped. No paper reproduction, performance, convergence, or real-robot safety claim is allowed.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Route Status

Strict Isaac Gym remains `blocked_on_torch_sm120`. Isaac Lab remains an engineering port.

The progressive empty-scene debug gate is `blocked_at_reset`: AppLauncher and SimulationContext construction pass, but reset-only times out. No Go2 import, P5/P6, training, paper reproduction, performance, convergence, or real-robot safety claim is allowed.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Route Boundary

P4.1.7 is an Isaac Lab engineering-port runtime isolation gate. It is not strict reproduction. Strict Isaac Gym remains blocked on the local Torch/SM120 compatibility boundary. The CPU reset variant result is only an engineering-port diagnostic and does not imply training readiness, convergence, or paper reproduction.

## P4.1.8 Boundary

P4.1.8 confirms CPU-device reset and finite empty-scene stepping only. It does not validate the GPU reset path, Isaac-based Go2 import, training, policy performance, convergence, or paper-scale behavior. The current status remains engineering-port diagnostics only.

## P4.1.9 Boundary

P4.1.9 adds a CPU-only shutdown cleanup policy and pure file-level Go2 normalization. It still does not validate Isaac-based Go2 import, USD conversion, GPU reset, training, convergence, performance, paper reproduction, or real robot safety.

The CPU-only path is diagnostic for the engineering port. Strict Isaac Gym remains blocked on `torch_sm120`.
# 2026-05-31 P5/P6 update

The current branch remains an engineering port. It must not be described as the
strict AllGaits reproduction route because the strict route is Isaac Gym +
PhysX + Unitree Go1 + PPO and remains blocked on the SM120 Torch/Isaac Gym gate.

## 2026-05-31 P6.1 update

P6.1 task registration and trainer-backend gates are engineering smoke gates
only. They are not strict reproduction gates.

## 2026-05-31 P6.2 update

The FK/IK command path and Go2 neutral joint target smoke remain engineering-port
work. They do not change the strict route status and must not be described as
AllGaits paper reproduction, locomotion quality evidence, or real robot safety
evidence.

## 2026-05-31 P6.3 update

P6.3 remains in the engineering-port route. The commanded reset/step smoke does
not reproduce the Isaac Gym + Go1 + PPO paper route and does not produce a paper
result.
## P6.4 Follow-On

P6.4 reinforces the route split. The official paper route remains Isaac Gym + PhysX + Unitree Go1 + PPO with paper-scale 4096-environment training. P6.4 is Isaac Lab + Go2 engineering-port smoke scaffolding only.

Do not describe P6.4 official Cartpole smoke, AllGaits-Go2 reset/step smoke, or any future 1-env/1-iteration gate as strict reproduction or paper evidence.
# P6.4.1 Follow-On

The P6.4.1 DirectRLEnv scaffold strengthens the Isaac Lab engineering-port route only. It does not revive the strict Isaac Gym route and does not reproduce the paper experiments.
