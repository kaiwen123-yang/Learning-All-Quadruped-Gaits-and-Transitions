# Reproduce

## P6.6/P7/P8 Blocked Runtime Extension

This gate is currently blocked by WSL command execution unavailability. Do not
run P7/P8 until a basic WSL liveness probe succeeds:

```bash
wsl echo WSL_EXEC_OK
```

Current status:

- P6.6 closure/evidence package: partial, documentation-only blocker package.
- P7 checkpoint load/rollout smoke: skipped.
- P8-A 1-env/3-iteration smoke: skipped.
- P8-B/P8-C optional smoke: skipped.

When WSL is healthy, rerun the safe gate sequence before any P8 command:

```bash
cd "$REPO_ROOT"
python3 -m pytest
python3 scripts/test_rsl_rl_config_discovery_smoke.py
```

Then use the existing CPU-only parent/child runtime wrappers. Keep P8 within
`num_envs<=2` and `max_iterations<=10`. Do not run paper-scale training, do not
claim performance/convergence/gait learning/COT, and do not control a real robot.

## P6.4.3 PXR Import RSL-RL Entrypoint Compatibility

This gate is not training. It only audits the `pxr` import path and RSL-RL config entry point compatibility after the P6.4.2 `warp` fix.

Current result:

- `python3 scripts/audit_pxr_import_entrypoints.py`: system Python, direct conda Python, and `isaaclab.sh -p` all failed to import `pxr.Usd` / `pxr.UsdGeom`.
- `python scripts/audit_pxr_import_and_dependency.py`: no local metadata-confirmed standalone provider for `pxr`, `usd-core`, `openusd`, or `usd-python`.
- `python3 scripts/test_rsl_rl_config_discovery_smoke.py`: failed on `ModuleNotFoundError: No module named 'pxr'`.
- `scripts/run_trainer_compatible_env_smoke_parent.py`: not run because config discovery failed.

Do not install guessed pxr/USD packages. Do not run P6.5, micro-training, `runner.learn`, PPO update, or checkpoint creation from this gate.

## P6.4.2 Warp Import RSL-RL Config Compatibility

This gate is not training. It only audits and repairs the metadata-confirmed `warp` import blocker, then reruns RSL-RL config discovery.

Current result:

- `warp-lang==1.14.0` installed inside `allgaits-isaaclab-py311` only after `reports/p6_4_2/warp_dependency_install_decision.md`.
- `import warp`: passed.
- `python3 scripts/test_rsl_rl_config_discovery_smoke.py`: failed after the warp fix on `ModuleNotFoundError: No module named 'pxr'`.
- `scripts/run_trainer_compatible_env_smoke_parent.py`: not run because config discovery failed.

Do not run P6.5, micro-training, `runner.learn`, PPO update, or checkpoint creation from this gate.

## P6.4.1 Trainer-Compatible Env Integration

Use only after WSL command execution is healthy. The 2026-06-02 runtime resume confirmed WSL execution is healthy, but RSL-RL config discovery currently fails on `ModuleNotFoundError: No module named 'warp'`:

```bash
export REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
export WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
export ISAACLAB_ROOT=$WORKSPACE_ROOT/external/IsaacLab
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-isaaclab-py311
export OMNI_KIT_ACCEPT_EULA=YES
export ALLGAITS_WORKSPACE_ROOT=$WORKSPACE_ROOT
```

Static/API checks, no Isaac runtime:

```bash
cd "$REPO_ROOT"
python3 scripts/inspect_isaaclab_env_task_api.py
python3 scripts/test_allgaits_go2_trainer_env_static_smoke.py
python3 scripts/test_rsl_rl_config_discovery_smoke.py
```

Trainer-compatible reset/step smoke, not training:

```bash
python scripts/run_trainer_compatible_env_smoke_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$WORKSPACE_ROOT" \
  --usd-path "$WORKSPACE_ROOT/external/assets/go2_urdf/usd/go2_description_normalized_imported.usd" \
  --prim-path "/World/Go2" \
  --task "AllGaits-Go2-RL-Smoke-v0" \
  --gait trot \
  --num-steps 20 \
  --dt 0.01 \
  --timeout-sec 1200 \
  --kill-grace-sec 30 \
  --output-json "$WORKSPACE_ROOT/reports/p6_4_1/trainer_compatible_env_smoke_result.json"
```

Do not run P6.5, micro-training, `runner.learn`, PPO update, or checkpoint creation from this gate.


Current P6.4.1 resume status:

- `python3 scripts/test_rsl_rl_config_discovery_smoke.py`: failed on missing `warp` during env cfg and agent cfg entry point imports.
- `scripts/run_trainer_compatible_env_smoke_parent.py`: not run because config discovery failed first.
- Next gate: RSL-RL config compatibility fix, not training.

## P6.4 Trainer Backend And RL Smoke

Use the ASCII workspace path for Isaac Lab commands:

```bash
export REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
export WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
export ISAACLAB_ROOT=$WORKSPACE_ROOT/external/IsaacLab
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-isaaclab-py311
export OMNI_KIT_ACCEPT_EULA=YES
export ALLGAITS_WORKSPACE_ROOT=$WORKSPACE_ROOT
```

Static checks:

```bash
cd "$REPO_ROOT"
python3 -m pytest
python3 scripts/test_allgaits_go2_rl_task_static_smoke.py
```

Official training stack smoke, not AllGaits:

```bash
cd "$ISAACLAB_ROOT"
./isaaclab.sh -p scripts/reinforcement_learning/rsl_rl/train.py \
  --task Isaac-Cartpole-Direct-v0 \
  --headless \
  --device cpu \
  --num_envs 1 \
  --max_iterations 1 \
  --logger tensorboard
```

AllGaits-Go2 RL env reset/step smoke, not training:

```bash
cd "$REPO_ROOT"
python scripts/run_allgaits_go2_rl_env_smoke_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$WORKSPACE_ROOT" \
  --usd-path "$WORKSPACE_ROOT/external/assets/go2_urdf/usd/go2_description_normalized_imported.usd" \
  --prim-path "/World/Go2" \
  --gait trot \
  --num-steps 20 \
  --dt 0.01 \
  --timeout-sec 900 \
  --kill-grace-sec 30 \
  --output-json "$WORKSPACE_ROOT/reports/p6_4/allgaits_go2_rl_env_smoke_result.json"
```

Do not run AllGaits-Go2 micro-training from this state. `AllGaits-Go2-RL-Smoke-v0` is not yet a trainer-compatible Isaac Lab `DirectRLEnv` registration.

## Stage 0: Audit Only

```bash
cd /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
git checkout repro/bootstrap
scripts/bootstrap_workspace.sh
scripts/env_check.sh
```

This records the current WSL, CUDA, Git, conda, Python, disk, memory, and environment-variable state. It does not install Isaac Gym, Isaac Lab, system packages, or CUDA changes.

## Stage 1: Educational Minimal Reproduction

```bash
python3 -m pytest
python scripts/plot_gait_timings.py
python scripts/smoke_cpg.py
scripts/sync_workspace.sh
```

Expected outputs:

- `$WORKSPACE_ROOT/results/gait_phase_matrices.json`
- `$WORKSPACE_ROOT/figures/gait_timings/*.png`
- `$WORKSPACE_ROOT/figures/cpg_smoke/*_smoke.png`
- `$WORKSPACE_ROOT/results/minimal_cpg/*.npz`
- `$WORKSPACE_ROOT/results/minimal_cpg/summary.json`
- `$WORKSPACE_ROOT/logs/minimal_cpg_smoke.log`
- `$OBSIDIAN_VAULT_DIR/06_Results/*.md`

## Stage 2: Strict Reproduction Gate

Do not start this without explicit approval. The strict path requires a separate Python 3.8 conda environment and Isaac Gym Preview 4 import/headless validation before any training.

Planning-only scripts:

```bash
bash scripts/check_install_prereqs_dryrun.sh
bash scripts/plan_create_conda_env.sh
bash scripts/plan_isaacgym_import_test.sh
bash scripts/plan_headless_sample_test.sh
```

These are DRY RUN scripts. They do not create environments, install packages, download SDKs, or run samples.

P3.1 approved validation command:

```bash
conda run -n allgaits-igym-py38 python scripts/test_isaacgym_import.py
```

Current result: `import isaacgym` failed with `libpython3.8.so.1.0` loader error. Stop here unless a new strict-route retry is approved. Do not run official headless samples, Go1 integration, RL training, or environment-count scaling while this gate is failed.

P3.1.1 closure command:

```bash
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-igym-py38
export LD_LIBRARY_PATH="$CONDA_PREFIX/lib:${LD_LIBRARY_PATH:-}"
python scripts/test_isaacgym_import_ldpath.py
python scripts/test_torch_cuda_smoke.py
```

Closure result: `LD_LIBRARY_PATH` fixed Isaac Gym import, but the Torch CUDA smoke test failed on RTX 5080 `sm_120` with `no kernel image is available for execution on the device`. Do not run official headless samples or Go1 integration under this strict stack.

## Stage 3: Engineering Port Gate

Use Isaac Lab only as an explicit engineering port. This is not a strict reproduction.

P4 target:

- Isaac Lab `v2.3.2`, commit `37ddf62`
- Isaac Sim 5.x
- Python 3.11
- PyTorch `2.7.0+cu128`
- Go2 URDF from `/mnt/c/Users/ykw/Desktop/Go2_URDF.zip`

Current P4 result:

- Go2 archive copied to `$WORKSPACE_ROOT/external/assets/go2_urdf/Go2_URDF.zip`.
- Archive SHA256: `690d6863813cd2854c90e0afef3cc8102e3613c91e8f53e4850b85be916852c5`.
- Go2 URDF stdlib audit passed.
- All 12 movable Go2 joints are present.
- Mapping is `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Previous Isaac Lab memory blocker was corrected to `blocked_by_wsl_memory_preflight`; after the WSL recheck, about 23.47 GiB RAM + 64 GiB swap was accepted only for install/import/headless smoke.
- `allgaits-isaaclab-py311` was created with Python 3.11.15.
- Isaac Sim / Isaac Lab packages installed for tag `v2.3.2`.
- P4.1.1 recorded the user's explicit NVIDIA Omniverse / Isaac Sim EULA acceptance and used temporary `OMNI_KIT_ACCEPT_EULA=YES` only for the current commands.
- ASCII path guard created `/home/kaiwen/allgaits_workspace -> $WORKSPACE_ROOT`; malformed Desktop path scan found no matching bad folder.
- Isaac Lab import passed after adding Isaac Lab `source/*` directories for discovery.
- Torch Blackwell smoke passed with `torch 2.7.0+cu128`, CUDA `12.8`, `torch.cuda.is_available()=True`, capability `[12, 0]`.
- P4.1.2 repaired `flatdict==4.0.1` and `gymnasium==1.2.1`; `flatdict` needed the approved `setuptools<82` / `--no-build-isolation` fallback.
- After repair, Isaac Lab import and Torch Blackwell smoke still passed.
- P4.1.3 installed only `prettytable==3.3.0`; `wcwidth` was already present and was not installed in this round.
- After repair, Isaac Lab import and Torch Blackwell smoke still passed.
- Empty-scene headless now fails on the next missing dependency, `hid`, which is outside the P4.1.3 allowlist.
- Go2 URDF normalization and import/USD smoke remain skipped because empty-scene headless did not pass.

Safe local checks that do not require Isaac Lab:

```bash
python3 scripts/audit_go2_urdf_asset.py
python3 scripts/check_go2_leg_order_mapping.py
python3 -m pytest tests/test_go2_urdf_audit_logic.py tests/test_go2_leg_order_mapping.py tests/test_isaaclab_script_paths.py
```

Do not install the package that provides `hid` or repair pip resolver conflicts without explicit approval and dependency evidence review. Do not run URDF import/USD conversion, RL training, environment scaling, or real robot control until the empty-scene dependency gate is repaired and the headless smoke passes.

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

## P4.1.5 Finite Empty Scene Shutdown Gate

Static check:

```bash
python3 -m pytest tests/test_isaaclab_finite_shutdown_script_static.py
```

Runtime command:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 180s ./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_empty_scene_finite_shutdown.py \
  --headless \
  --num_steps 20 \
  --dt 0.01 \
  --output-json /mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/reports/isaaclab_finite_empty_scene_shutdown_result.json
```

Current result: `finite_empty_scene_timeout`. Stop here before Go2 normalization/import, P5 skeleton, or any P6 smoke.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Empty Scene Debug

Run only inside `allgaits-isaaclab-py311` with temporary `OMNI_KIT_ACCEPT_EULA=YES`:

```bash
./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_progressive_empty_scene_debug.py --headless --mode app_launcher_only --output-json "$WORKSPACE_ROOT/reports/empty_scene_debug/app_launcher_only_result.json"
./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_progressive_empty_scene_debug.py --headless --mode sim_context_only --output-json "$WORKSPACE_ROOT/reports/empty_scene_debug/sim_context_only_result.json"
./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_progressive_empty_scene_debug.py --headless --mode reset_only --output-json "$WORKSPACE_ROOT/reports/empty_scene_debug/reset_only_result.json"
```

Current result: `blocked_at_reset`. Stop before one-step, twenty-step, Go2 import, P5/P6, or training until reset is debugged.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Reset Variant Debug Reproduction

This gate uses the existing `allgaits-isaaclab-py311` environment and temporary `OMNI_KIT_ACCEPT_EULA=YES`. It does not install packages and does not run training.

```bash
export REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions
export CANONICAL_WORKSPACE_ROOT=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
export ASCII_WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
export ISAACLAB_ROOT=$ASCII_WORKSPACE_ROOT/external/IsaacLab
export OMNI_KIT_ACCEPT_EULA=YES
export PYTHONUNBUFFERED=1

cd "$ISAACLAB_ROOT"
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-isaaclab-py311

timeout -k 10s 300s ./isaaclab.sh -p "$REPO_ROOT/scripts/test_isaaclab_reset_variants.py" \
  --headless \
  --variant cpu_device_reset \
  --num_steps 1 \
  --dt 0.01 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/reset_debug/first_successful_variant_one_step_result.json"
```

Run this only after WSL exec is available. It is the pending one-step confirmation for the CPU reset variant.

## P4.1.8 CPU Step Confirmation Commands

The confirmed CPU path uses `SimulationCfg(device="cpu")` through `scripts/test_isaaclab_reset_variants.py`.

```bash
cd "$ISAACLAB_ROOT"
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda activate allgaits-isaaclab-py311
export OMNI_KIT_ACCEPT_EULA=YES
export ALLGAITS_WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
export CANONICAL_WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace
export PYTHONUNBUFFERED=1

timeout -k 30s 300s ./isaaclab.sh -p "$REPO_ROOT/scripts/test_isaaclab_reset_variants.py" \
  --headless \
  --variant cpu_device_reset \
  --num_steps 1 \
  --dt 0.01 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/cpu_step_debug/cpu_device_one_step_result.json"

timeout -k 30s 420s ./isaaclab.sh -p "$REPO_ROOT/scripts/test_isaaclab_reset_variants.py" \
  --headless \
  --variant cpu_device_reset \
  --num_steps 20 \
  --dt 0.01 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/cpu_step_debug/cpu_device_twenty_step_result.json"
```

Both commands currently complete stepping and then hang in `simulation_app.close()`. External timeout cleanup is required.

## P4.1.9 Process-Isolated CPU Smoke

Use the parent runner for CPU-only Isaac Lab smoke tests that may hang in close:

```bash
python scripts/run_isaaclab_cpu_step_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$ASCII_WORKSPACE_ROOT" \
  --num-steps 20 \
  --dt 0.01 \
  --timeout-sec 420 \
  --kill-grace-sec 30 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/shutdown_debug/process_isolated_cpu_smoke_result.json"
```

This runner starts a child process group, waits for step-success JSON, then terminates only the child process group if close hangs.

## P4.3 Go2 Import/USD CPU-Only Parent/Child Smoke

Use the Go2 parent runner only after pure normalization is present and the shutdown policy is accepted:

```bash
python scripts/run_go2_urdf_import_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$CANONICAL_WORKSPACE_ROOT" \
  --normalized-urdf "$NORMALIZED_GO2_URDF" \
  --usd-dir "$CANONICAL_WORKSPACE_ROOT/external/assets/go2_urdf/usd" \
  --results-dir "$CANONICAL_WORKSPACE_ROOT/results/go2_asset_smoke" \
  --num-steps 1 \
  --dt 0.01 \
  --timeout-sec 600 \
  --kill-grace-sec 30 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/go2_import_debug/go2_urdf_import_parent_result.json"
```

Current result: USD conversion, asset spawn, CPU reset, and one CPU step passed. Clean close still does not return, so parent/child controlled termination remains required.
# 2026-05-31 P5/P6 reproduce notes

P5 dry-run:

```bash
python3 scripts/test_allgaits_go2_cpg_adapter_dryrun.py
```

P5.1 Go2 asset smoke requires the existing Isaac Lab environment and must use
`scripts/run_go2_asset_reset_step_parent.py` with CPU-only parent/child timeout
policy. Do not run P6 training without a separate approved gate.

## P6.1 static task registration smoke

```bash
python3 scripts/test_allgaits_go2_task_registration_smoke.py --static-only
```

This mode is static only. It does not import Isaac Lab runtime, does not call
`gym.make`, does not reset/step an environment, and does not train.

## P6.2 command path checks

Offline checks:

```bash
python3 scripts/audit_go2_kinematic_chains.py
python3 scripts/test_allgaits_go2_action_to_joint_targets_dryrun.py
python3 scripts/inspect_isaaclab_articulation_action_api.py
python3 -m pytest tests/test_go2_kinematics_static.py tests/test_go2_ik_solver.py tests/test_action_to_joint_targets.py tests/test_command_safety_limits.py tests/test_pd_command_spec.py tests/test_command_path_no_runtime.py
```

Optional bounded Isaac smoke:

```bash
python scripts/run_go2_joint_target_smoke_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$CANONICAL_WORKSPACE_ROOT" \
  --usd-path "$GO2_USD_PATH" \
  --prim-path "/World/Go2" \
  --num-steps 5 \
  --dt 0.01 \
  --timeout-sec 600 \
  --kill-grace-sec 30 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/p6_2/go2_joint_target_smoke_result.json"
```

Do not run official training stack smoke, RL training, AllGaits-Go2
micro-training, or real robot control as part of P6.2.

## P6.3 commanded reset/step smoke

First plan bounded targets:

```bash
python3 scripts/plan_allgaits_go2_commanded_targets.py \
  --max-runtime-delta 0.03 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/p6_3/commanded_target_plan.json"
```

Then run the parent script under the Isaac Lab conda environment with one of
these modes:

- `neutral_hold`
- `tiny_perturbation`
- `commanded_single_gait`
- `commanded_all_gaits_snapshot`

All P6.3 runtime commands must remain CPU-only, headless, parent/child isolated,
timeout bounded, and must not train or control real robots.

## P6.4.4 / P6.5 runtime commands

RSL-RL config discovery must use the AppLauncher bootstrap wrapper:

```bash
python scripts/run_rsl_rl_config_discovery_bootstrap_parent.py \
  --isaaclab-root "$ISAACLAB_ROOT" \
  --repo-root "$REPO_ROOT" \
  --workspace-root "$CANONICAL_WORKSPACE_ROOT" \
  --timeout-sec 600 \
  --kill-grace-sec 30 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/megarun_p6_4_4_to_p6_5/rsl_rl_config_discovery_bootstrap_result.json"
```

P6.5 uses the dedicated small controlled training parent wrapper with
`num_envs=1`, `max_iterations=1`, CPU-only, headless mode, and ignored output
directories. Do not use it for paper-scale training or performance claims.
