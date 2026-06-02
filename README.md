# Learning All Quadruped Gaits And Transitions

This repository is the reproducibility workspace for "AllGaits: Learning All Quadruped Gaits and Transitions".

## Current P6.6/P7/P8 Status

P6.6/P7/P8 was started from the P6.5 branch but stopped before runtime because
WSL command execution was unavailable. PowerShell was live, but `wsl echo
WSL_EXEC_OK` timed out. No Isaac runtime, P7 rollout, P8 training, package
install, dependency repair, checkpoint creation, video, real robot control, or
GPU reset path was run in this round.

Carried status from P6.5:

- P6.5 1-env/1-iteration AllGaits-Go2 training-loop smoke passed.
- The result is a training-loop smoke only.
- It does not prove locomotion, gait learning, convergence, performance, COT,
  strict reproduction, paper reproduction, or real robot safety.

P6.6/P7/P8 current result:

- P6.6 closure/evidence package: partial, blocker documentation only.
- P7 evaluation/logging harness: skipped.
- P8 small controlled training smoke: skipped.
- Strict paper reproduction: not complete.

## Current P6.4.3 Status

P6.4.3 investigated the P6.4.2 `ModuleNotFoundError: No module named 'pxr'` blocker for RSL-RL config discovery.

- Branch: `repro/p6-4-3-pxr-import-rsl-rl-entrypoint-safe`.
- `pxr` import audit: system Python, direct conda Python, and `isaaclab.sh -p` all failed to import `pxr.Usd` / `pxr.UsdGeom`.
- Metadata audit: no local metadata-confirmed standalone provider/package/constraint for `pxr`, `usd-core`, `openusd`, or `usd-python`.
- Fix path: `blocked`; no pxr-related package was installed.
- RSL-RL config discovery: still failed on missing `pxr`.
- Trainer-compatible reset/step smoke: skipped because config discovery failed.
- P6.5 readiness: `not_ready`.

No training, PPO update, micro-training, checkpoint, video, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, strict reproduction claim, real robot safety claim, or real robot control is included.

## Current P6.4.2 Status

P6.4.2 fixed the previous P6.4.1 missing `warp` import blocker for RSL-RL config discovery, but did not complete the runtime gates.

- Branch: `repro/p6-4-2-warp-import-rsl-rl-config-safe`.
- Fix path: metadata-confirmed `warp-lang` dependency install inside `allgaits-isaaclab-py311` only.
- Installed package: `warp-lang==1.14.0`.
- `import warp`: passed.
- RSL-RL config discovery after warp fix: failed on `ModuleNotFoundError: No module named 'pxr'`.
- Trainer-compatible reset/step smoke: skipped because config discovery failed.
- P6.5 readiness: `not_ready`.

No training, PPO update, micro-training, checkpoint, video, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, strict reproduction claim, real robot safety claim, or real robot control is included.

## Current P6.4.1 Status

P6.4.1 added the first trainer-compatible AllGaits-Go2 env integration scaffold for `AllGaits-Go2-RL-Smoke-v0`.

- Branch: `repro/p6-4-1-runtime-resume-after-wsl-recovery`.
- Env type: Isaac Lab `DirectRLEnv` source skeleton.
- Registration: Gymnasium string entry points for env cfg and RSL-RL cfg.
- Action: unchanged `a=[mu, omega] in R^8`.
- Static trainer env smoke: passed.
- WSL command execution: restored for this resume gate.
- Isaac Lab import and Torch smoke: passed in `allgaits-isaaclab-py311`.
- RSL-RL config discovery: attempted and failed because env cfg and agent cfg entry point imports raised `ModuleNotFoundError: No module named 'warp'`.
- Trainer-compatible reset/step smoke: skipped because RSL-RL config discovery failed first.
- P6.5 readiness: `not_ready`.
- P6.5 small controlled training: not started and still requires separate explicit approval.

No training, PPO update, micro-training, checkpoint, video, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, strict reproduction claim, real robot safety claim, or real robot control is included.

## Current P6.4 Status

P6.4 completed the trainer backend and small controlled RL smoke gates for the Isaac Lab + Go2 engineering port.

- Branch: `repro/p6-4-trainer-backend-small-rl-smoke-safe`.
- Trainer backend: `rsl_rl` available via `rsl-rl-lib==3.1.2`; `rl_games` and `skrl` intentionally remain missing.
- Official Isaac Lab smoke: passed on `Isaac-Cartpole-Direct-v0`, CPU, headless, `num_envs=1`, `max_iterations=1`.
- AllGaits-Go2 RL task skeleton: added as `AllGaits-Go2-RL-Smoke-v0`.
- AllGaits-Go2 RL reset/step smoke: passed controlled termination, 20 steps, finite observation and reward.
- AllGaits-Go2 micro-training: skipped because the task is not yet a trainer-compatible Isaac Lab `DirectRLEnv` registration.

This remains an engineering port only. There is no performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, strict reproduction claim, real robot safety claim, or real robot control.

## Current P4.3 Status

The Isaac Lab engineering-port Go2 asset gate has passed under CPU-only parent/child isolation. The normalized Go2 URDF converted to USD with the official Isaac Lab converter, spawned at `/World/Go2`, reset on CPU, and completed one step. Clean close still hangs, so isolated child cleanup remains required. No training, P5/P6, performance, convergence, strict reproduction, or real robot claim is included.

The current milestone is an educational minimal reproduction of:

- gait contact timing and phase-bias matrices,
- four-leg CPG rhythm generation,
- pattern formation from CPG states to foot trajectories,
- smoke-test plots and numerical outputs.

No Isaac Gym, Isaac Lab, or RL training was installed or started in the first stage.

P3.1 later created the approved isolated `allgaits-igym-py38` environment and installed the local Isaac Gym Preview 4 Python package. P3.1.1 proved the import failure can be fixed with command-scoped `LD_LIBRARY_PATH`, but the strict route is now blocked because PyTorch CUDA cannot execute a minimal kernel on RTX 5080 `sm_120`. No headless sample or training was run.

P4 switches to the approved Isaac Lab engineering port route. This is not a strict reproduction. The target is Isaac Lab `v2.3.2` / Isaac Sim 5.x / Python 3.11 with a Go2 URDF asset gate. P4.1 corrected the previous memory result to `blocked_by_wsl_memory_preflight`, then resolved it only for install/import/headless under the user-approved 24G WSL policy. P4.1.1 used the user's explicit EULA acceptance through temporary `OMNI_KIT_ACCEPT_EULA=YES`; Isaac Lab import and Torch Blackwell CUDA smoke passed. P4.1.2 repaired `flatdict` and `gymnasium`; P4.1.3 repaired `prettytable`; empty-scene headless is now blocked by missing `hid`.

## Paths

```bash
REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
WORKSPACE_ROOT=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
ASCII_WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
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

- Branch: `repro/isaaclab-prettytable-headless-go2-retry`
- Stage: P4.1.3 Isaac Lab prettytable repair/headless retry under 24G WSL policy
- Strict Isaac Gym reproduction: blocked on RTX 5080 `sm_120`
- Strict Isaac Gym feasibility plan: local package hash, extraction, conda env, pip install, and loader-path import succeeded; minimal Torch CUDA kernel failed with `no kernel image is available for execution on the device`
- P3.2 Go1/legged_gym strict integration: cancelled/no-go
- Isaac Lab engineering port: in progress; install completed, EULA import gate passed, Torch Blackwell smoke passed, `flatdict`/`gymnasium`/`prettytable` repaired, empty-scene headless blocked by missing `hid`
- WSL memory: about 23.47 GiB RAM + 64 GiB swap; below official 32 GB recommendation, accepted only for install/import/headless smoke
- ASCII path guard: `/home/kaiwen/allgaits_workspace` points to the canonical Windows workspace; malformed Desktop path scan found no matches
- Go2 URDF asset audit: done
- Go2 leg mapping: done, `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`
- Go2 URDF normalization/import: skipped until empty-scene headless passes
- Training: not started

## Paper Source

The local paper PDF is archived outside Git at:

`$WORKSPACE_ROOT/papers/2411.04787v1.pdf`

Verify it with:

```bash
python3 scripts/verify_paper_source.py
```

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

Run id: `LONGRUN_P4_1_4_TO_P6_SAFE_AUTOPROGRESS_DEPENDENCY_HEADLESS_GO2_PORT_AND_MICRO_TRAINING_SMOKE`

- Branch: `repro/longrun-isaaclab-headless-go2-p5-p6-safe`.
- Strict Isaac Gym remains `blocked_on_torch_sm120`.
- P3.2 strict Go1/legged_gym integration remains `cancelled/no_go`.
- Isaac Lab route remains an engineering port, not strict reproduction.
- Direct approved repair: `hidapi==0.14.0.post2`; `import hid` passed.
- Autogate iteration 1: official empty scene next exposed missing local module `isaaclab`; repaired as local editable `isaaclab==0.54.2` with `--no-deps` only.
- `packaging==26.2` and `psutil==7.2.2` were not modified.
- Isaac Lab import passed after repairs.
- Torch Blackwell smoke passed with `torch==2.7.0+cu128`, `torch.version.cuda==12.8`, CUDA available, capability `[12, 0]`.
- Empty scene headless reached AppLauncher/SimulationContext but did not close inside the bounded window; classified as `empty_scene_headless_timeout_after_startup_needs_manual_review`.
- The leftover empty-scene process was terminated after the outer tool timeout; no `create_empty` process remained.
- Go2 URDF normalization/import were skipped because empty scene did not pass.
- P5 skeleton was skipped because the Isaac Lab + Go2 asset gates did not pass.
- P6.0 official training stack and AllGaits-Go2 micro-training were skipped.
- No performance, convergence, paper reproduction, strict reproduction, or real robot safety claim is allowed.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Finite Empty Scene Gate

The P4.1.5 branch added `scripts/test_isaaclab_empty_scene_finite_shutdown.py` and a static test for it. The script is intended to replace the official tutorial's unbounded `while simulation_app.is_running()` loop with a finite reset/step/close smoke.

Result: Isaac Lab import and Torch Blackwell smoke still pass in `allgaits-isaaclab-py311`, but the finite empty-scene shutdown run timed out after reaching AppLauncher and SimulationContext-related output. It did not write runtime JSON or call close. Go2 URDF normalization/import, P5 skeleton, and P6 training smoke were skipped.

This remains an Isaac Lab engineering port, not strict reproduction. No training, performance claim, convergence claim, paper reproduction claim, or real-robot safety claim is made.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Empty Scene Debug

P4.1.6 isolated the empty-scene blocker to reset. AppLauncher-only and SimulationContext-only modes passed; reset-only timed out after `before_reset`.

The Isaac Lab route remains an engineering port. Go2 import, P5/P6, training, performance claims, convergence claims, paper reproduction claims, and real robot use remain blocked.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Reset Runtime Variant Debug

The Isaac Lab engineering-port empty-scene gate is currently narrowed to `sim.reset()`. CUDA/default reset variants hang at `before_reset` after PhysX GPU solver and broadphase fallback warnings. The CPU device variant, `SimulationCfg(device="cpu")`, reaches `after_reset`, but one-step confirmation is still pending because WSL exec became unavailable after that run and visible WSL client processes belonged to another project.

Current empty-scene gate status: `reset_passed_step_unconfirmed_wsl_exec_unavailable`.

No training, Go2 import, USD conversion, P5/P6 work, performance claim, convergence claim, paper reproduction claim, strict reproduction claim, or real robot control is included in P4.1.7.

## P4.1.8 CPU Step Confirmation Gate

The CPU-device Isaac Lab empty-scene path now completes finite stepping:

- one-step: `reset_success=true`, `step_count_completed=1`;
- twenty-step: `reset_success=true`, `step_count_completed=20`;
- both runs hung at shutdown with `close_called=true`, `close_returned=false`;
- `timeout -k` controlled cleanup and no exact debug-script leftover remained;
- WSL exec stayed healthy after the runs.

Current empty-scene gate status: `cpu_steps_passed_shutdown_hang_controlled`.

GPU reset remains unresolved after PhysX GPU solver/broadphase fallback warnings. Go2 import, USD conversion, P5/P6, and training remain skipped.

## P4.1.9 Shutdown Policy And Pure Go2 Normalization

The CPU-only Isaac Lab smoke path now has a controlled shutdown policy:

- child process completes CPU reset and 20 steps;
- child writes JSON before `simulation_app.close()`;
- close still hangs;
- parent terminates only the child process group;
- no exact child process remains.

Shutdown policy: `process_isolated_controlled_termination_required`.

Pure Go2 URDF normalization passed without starting Isaac runtime or converting USD. The normalized copy is under:

`/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`

Isaac-based Go2 import remains skipped until a CPU-only import gate uses the parent/child isolation policy.
# 2026-05-31 P5/P6 summary

This branch adds a pure Python AllGaits CPG-to-IsaacLab Go2 adapter skeleton and
safe smoke gates. It validates the adapter dry-run and Go2 USD CPU reset/step
path, but it does not train, does not claim convergence, and is not strict paper
reproduction.

## 2026-05-31 P6.1 summary

P6.1 adds static task-registration metadata for `AllGaits-Go2-Smoke-v0` and
trainer-backend dependency gates. It does not launch official training and does
not run AllGaits-Go2 micro-training because trainer backends are missing and no
IK/PD command path exists.

## 2026-05-31 P6.2 summary

P6.2 adds a pure offline FK/IK command path and safety gates for the Isaac Lab +
Go2 engineering port. The CPG-to-IK dry-run passed for all 9 gait templates, and
a CPU-only parent/child Go2 neutral joint target smoke completed spawn, reset,
joint-order validation, target application, and 5 steps with controlled
termination.

This is still not strict reproduction, not training, not locomotion evaluation,
and not safe for real robot deployment.

## 2026-05-31 P6.3 summary

P6.3 runs bounded AllGaits-Go2 commanded reset/step smokes in Isaac Lab CPU
simulation. The sequence passed neutral hold, tiny perturbation, one `trot`
command snapshot, and 9 one-step gait snapshots with controlled parent/child
termination. Runtime joint targets were blended to `max_delta <= 0.03 rad`.

This remains an engineering-port smoke only: no training, no official training
stack smoke, no micro-training, no torque-level PD validation, no performance or
convergence claim, no paper reproduction claim, and no real robot control.

## 2026-06-02 P6.4.4/P6.5 Runtime Smoke

P6.4.4 confirmed the local Isaac Sim extension-cache `pxr` provider and showed
that AppLauncher bootstrap makes the real Isaac Lab cfg entry points importable.
RSL-RL config discovery and trainer-compatible AllGaits-Go2 reset/step passed.

P6.5 then ran a CPU-only, headless, parent/child isolated RSL-RL smoke with
`num_envs=1` and `max_iterations=1`. The loop started and exited. This is
training loop smoke only, no learning/performance claim.

This project remains an Isaac Lab + Go2 engineering port, not strict AllGaits
paper reproduction and not safe for real robot deployment.
