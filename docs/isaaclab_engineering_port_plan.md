# Isaac Lab Engineering Port Plan

## P4.3 Go2 Asset Gate Update

P4.3 completed the first Isaac-based Go2 import/USD smoke under the CPU-only parent/child shutdown policy:

- Pure Go2 URDF normalization: `done`.
- Official Isaac Lab URDF converter API: `found`.
- Go2 USD conversion: `done`.
- Go2 asset spawn: `done`.
- Go2 CPU one-step smoke: `done`.
- Shutdown policy: `process_isolated_controlled_termination_required`.
- GPU reset path: `unresolved_blocked_at_reset_after_physx_gpu_pipeline_warnings`.

This makes P5 pure adapter skeleton ready for explicit authorization. It still does not permit RL training, performance claims, convergence claims, strict reproduction claims, or real robot control.

Generated: 2026-05-30

## Route Decision

The strict Isaac Gym route is closed as `blocked_on_torch_sm120`. P3.2 Go1/legged_gym strict integration is cancelled/no-go under the current stack.

The active fallback is an Isaac Lab engineering port, not a strict reproduction.

Strict reproduction attempt:

- paper stack: Isaac Gym + PhysX + Unitree Go1 + PPO;
- attempted through P3.1.1;
- blocked because PyTorch CUDA in the strict Isaac Gym environment cannot execute a minimal kernel on RTX 5080 `sm_120`.

Engineering port:

- target stack: Isaac Lab + Isaac Sim 5.x + Python 3.11 + Go2 URDF;
- objective: rebuild the AllGaits behavioral interface in a maintained simulator stack;
- status: install completed under user-approved 24G policy; EULA import and Torch CUDA smokes passed; P4.1.2 repaired `flatdict` and `gymnasium`; P4.1.3 repaired `prettytable`; empty-scene headless is now blocked by missing `hid`.

## Version Selection

Recommended Isaac Lab target: `v2.3.2`, commit `37ddf62`.

Rationale:

- Isaac Lab `v2.3.X` supports Isaac Sim 4.5 / 5.0 / 5.1.
- The `v2.3.2` release is a stable tag from the 5.x/Python 3.11 line.
- The requested route is Isaac Sim 5.x and Python 3.11, not the `develop` / Isaac Lab 3.0 beta route.
- Official install docs for this line use Python 3.11 and PyTorch `2.7.0` / CUDA `cu128`, which is the relevant Blackwell route.

Official references:

- https://github.com/isaac-sim/IsaacLab/releases/tag/v2.3.2
- https://raw.githubusercontent.com/isaac-sim/IsaacLab/v2.3.2/README.md
- https://isaac-sim.github.io/IsaacLab/v2.3.0/source/setup/installation/pip_installation.html
- https://isaac-sim.github.io/IsaacLab/v2.3.0/source/refs/release_notes.html
- https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/requirements.html

## P4.1 Local Gate

Original P4 preflight found WSL visible RAM of about 15 GiB. That stopped before installation. The previous wording `isaaclab_install_failed` has been corrected to `blocked_by_wsl_memory_preflight` because installation had not started.

After the user updated `%UserProfile%\.wslconfig` and restarted WSL, P4.1 found:

- Ubuntu WSL: 22.04 line.
- GPU: NVIDIA GeForce RTX 5080 Laptop GPU.
- Driver: 592.01.
- Compute capability: 12.0.
- VRAM: 16 GB class.
- Windows workspace free space: about 115 GB.
- Conda: available.
- WSL visible RAM: about 23.47 GiB.
- Swap: about 64 GiB.

Official Isaac Lab / Isaac Sim guidance still recommends 32 GB RAM or more. The user deliberately accepted 24 GB WSL RAM plus 64 GB swap only for install/import/headless/asset smoke, not for training.

P4.1 memory status:

- `blocked_by_wsl_memory_preflight=resolved_for_install_import_headless_under_user_24g_policy`
- `memory_below_official_recommended=true`
- `memory_user_accepted_24g_plus_swap=true`
- `training_allowed=false`

## Install Path Used

```bash
source "$HOME/miniconda3/etc/profile.d/conda.sh"
conda create -y -n allgaits-isaaclab-py311 python=3.11
conda activate allgaits-isaaclab-py311

cd "$WORKSPACE_ROOT/external/IsaacLab"
git checkout v2.3.2

python -m pip install --upgrade pip
python -m pip install "isaacsim[all,extscache]==5.1.0" --extra-index-url https://pypi.nvidia.com
python -m pip install -U torch==2.7.0 torchvision==0.22.0 --index-url https://download.pytorch.org/whl/cu128
./isaaclab.sh --install none
```

`--install none` is intentional for the first gate because this round forbids `sudo` and `apt`; full learning-framework installs can pull optional dependencies that document system packages.

Result: the environment was created and package/source install completed. The first import gate then failed because Isaac Sim prompted for NVIDIA Omniverse EULA acceptance in a noninteractive shell.

P4.1.1 result:

- User explicitly accepted the NVIDIA Omniverse / Isaac Sim EULA.
- Temporary `OMNI_KIT_ACCEPT_EULA=YES` was used only in current commands.
- `/home/kaiwen/allgaits_workspace` was created as an ASCII symlink to the canonical Windows workspace.
- Isaac Lab import passed.
- Torch Blackwell smoke passed.
- Empty-scene headless failed after Isaac Sim startup because `flatdict` and `gymnasium` are missing.
- Go2 URDF normalization/import were skipped by gate.

P4.1.2 result:

- `flatdict==4.0.1` and `gymnasium==1.2.1` were installed in the existing conda env.
- The approved `setuptools<82` / `--no-build-isolation` fallback was required for `flatdict`.
- `pip check` reports a `packaging` version conflict after the fallback.
- Isaac Lab import and Torch CUDA smoke still pass.
- Empty-scene headless now reports missing `prettytable`; local setup.py lists `prettytable==3.3.0`.
- `prettytable` was not installed because it was outside the P4.1.2 allowlist.
- Go2 URDF normalization/import were skipped by gate.

P4.1.3 result:

- `prettytable==3.3.0` was installed in the existing `allgaits-isaaclab-py311` environment.
- `wcwidth==0.7.0` was already present and was not installed in this round.
- `packaging==26.2` and `psutil==7.2.2` resolver conflicts remain documented and unrepaired.
- Isaac Lab import and Torch CUDA smoke still pass.
- Empty-scene headless now reports missing `hid`.
- `hid` was not installed because it was outside the P4.1.3 allowlist.
- Go2 URDF normalization/import were skipped by gate.

## Smoke Command After Import Is Unblocked

Use the official wrapper and only headless examples:

```bash
./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

If the script path or `--headless` flag changes, stop and record an issue instead of guessing. Do not install missing dependencies without explicit approval and local setup/official-doc evidence.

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

## P4.1.5 Finite Empty Scene Update

The official `create_empty.py` timeout is now a `clean_start_timeout_candidate` because the official tutorial loops until the app is externally stopped. A finite shutdown script was added to test bounded reset/step/close behavior.

Runtime result: `finite_empty_scene_timeout`. The finite command reached AppLauncher and SimulationContext-related output but did not reach the finite setup-complete marker or write JSON before timeout. Go2 normalization/import and P5 were skipped.

No package repair, dependency resolver change, shell profile edit, training, USD conversion, viewer run, or real robot control was performed.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Empty Scene Debug

The progressive debug gate passed AppLauncher-only and SimulationContext-only modes, then timed out at reset-only after writing `before_reset`. The current blocker is `blocked_at_reset`.

Go2 URDF normalization/import, P5/P6, and training remain gated behind a passing empty-scene reset/step/close sequence.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Reset Runtime Variant Debug

P4.1.7 remains within the Isaac Lab engineering port route. It does not change dependencies or run training. The current finding is that `SimulationCfg(device="cpu")` can complete `sim.reset()` in the empty scene, while CUDA/default reset variants hang at `before_reset` after PhysX GPU solver and broadphase fallback warnings.

The Go2 asset gate remains waiting for the empty-scene gate. It can only continue after the first successful reset variant is confirmed with a finite one-step smoke.

## P4.1.8 CPU Step Confirmation

CPU-only reset and finite stepping are now confirmed for one-step and twenty-step empty-scene runs. Shutdown is still not clean: `simulation_app.close()` does not return, but `timeout -k` controlled cleanup and no exact debug-script leftover remained.

Planning implication:

- Pure Go2 URDF normalization can be allowed next because it is asset processing.
- Isaac-based Go2 import/USD smoke should wait for a shutdown/cleanup gate or an explicit CPU-only cleanup policy.
- GPU reset remains unresolved after PhysX GPU pipeline warnings.

## P4.1.9 Shutdown Policy And Pure Go2 Normalization

P4.1.9 established `process_isolated_controlled_termination_required` for CPU-only Isaac Lab smoke tests. The child writes reset/step success before close, and the parent terminates the child process group if `simulation_app.close()` hangs.

Pure Go2 URDF normalization passed and generated the normalized copy under the workspace external assets directory. Isaac-based Go2 import remains skipped until the next CPU-only import gate uses the parent/child isolation policy.

Current next step: authorize Isaac-based Go2 import only under parent/child isolation and timeout policy, or run one more shutdown-specific debug if clean close is required first.
# 2026-05-31 P5/P6 update

P5 is now an Isaac-free adapter skeleton plus dry-run validation. P6 remains a
future task-registration/training-stack gate because trainer dependencies are
missing and no AllGaits-Go2 task is registered.

## 2026-05-31 P6.1 update

P6.1 adds static task-registration metadata for `AllGaits-Go2-Smoke-v0`.
Trainer and micro-training paths remain blocked.

## 2026-05-31 P6.2 update

P6.2 adds the offline IK/PD command path and a bounded CPU-only neutral Go2
joint target smoke. The smoke validates Articulation joint names, applies a
neutral position target, steps five times, and exits through controlled parent
termination because clean close still hangs.

This still does not authorize training or paper-result claims. The next
engineering gate is P6.3 commanded reset/step using the validated command path.

## 2026-05-31 P6.3 update

P6.3 passed a bounded AllGaits-Go2 commanded reset/step smoke sequence under the
Isaac Lab engineering port: neutral hold, tiny perturbation, one `trot` command
snapshot, and 9 one-step gait snapshots. This does not constitute training,
locomotion evaluation, or strict reproduction.
## P6.4 Follow-On

P6.4 advances the Isaac Lab engineering port through trainer backend and runtime smoke gates:

- `rsl_rl` backend installed via the narrow local metadata gate.
- Official Cartpole RSL-RL stack smoke passed with CPU, one environment, and one iteration.
- AllGaits-Go2 RL static/runtime skeleton passed reset/step smoke.
- AllGaits-Go2 micro-training skipped because trainer-compatible task registration is not implemented.

The route remains an engineering port, not strict reproduction.
# P6.4.1 Follow-On

P6.4.1 adds a DirectRLEnv-compatible source skeleton for `AllGaits-Go2-RL-Smoke-v0`. The runtime smoke and RSL-RL config discovery remain blocked until WSL command execution is available. This remains an engineering port, not a strict reproduction.
