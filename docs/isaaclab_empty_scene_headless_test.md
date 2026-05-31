# Isaac Lab Empty Scene Headless Test

Generated: 2026-05-31

## Status

`failed_missing_next_dependency`

Failure type:

`empty_scene_headless_missing_next_dependency`

## P4.1.3 Update

P4.1.3 installed only the approved local Isaac Lab dependency `prettytable==3.3.0`. `wcwidth` was already present as `0.7.0` and was not installed in this round.

The import gate and Torch Blackwell smoke still passed after this repair. The official empty-scene headless command then failed on the next missing Python module:

```text
ModuleNotFoundError: No module named 'hid'
```

`hid` was not installed because it was outside the P4.1.3 allowlist. Go2 URDF normalization and import/USD smoke remain skipped until empty-scene headless passes.

P4.1.3 reports:

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_after_prettytable_repair.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_prettytable_repair_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_prettytable_repair_result.json`

## P4.1.2 Result

P4.1.2 repaired the previously observed `flatdict` and `gymnasium` blockers, then retried the official local command:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

The wrapper used the current conda env `PATH`, temporary `OMNI_KIT_ACCEPT_EULA=YES`, ASCII workspace path, and command-scoped Isaac Lab `source/*` `PYTHONPATH`.

## Result

Isaac Sim launched and Isaac Lab reached `SimulationContext`, but extension startup logged the next missing Python module:

```text
ModuleNotFoundError: No module named 'prettytable'
```

Local Isaac Lab `source/isaaclab/setup.py` lists:

```text
24:     "prettytable==3.3.0",
```

`prettytable` was not installed because it was outside this round's approved allowlist. The tutorial script is an infinite simulation loop; after timeout handling failed to clean the child process, the residual `create_empty.py --headless` process was killed manually to enforce the no-long-simulation boundary.

No viewer, RL training, Go2 import, USD conversion, or real robot control was started.

Reports:

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_after_dependency_repair.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_dependency_repair_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_dependency_repair_result.json`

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

## P4.1.5 Finite Shutdown Gate

The official `create_empty.py` timeout is now interpreted as `clean_start_timeout_candidate` before finite confirmation because the official tutorial loops on `while simulation_app.is_running()` and is normally stopped externally.

A finite local script was created:

```bash
scripts/test_isaaclab_empty_scene_finite_shutdown.py
```

The finite run reached AppLauncher and SimulationContext-related output but did not write JSON or reach the finite setup-complete marker before the bounded command window was exceeded.

Result:

- Finite shutdown status: `failed`
- Failure type: `finite_empty_scene_timeout`
- `reset_success=false`
- `step_count_completed=0`
- `close_called=false`
- Official timeout reinterpretation: `still_unknown`

Go2 normalization/import and P5 skeleton remain skipped. No dependency repair, training, viewer run, or real robot control was performed.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Debug Gate

P4.1.6 added `scripts/test_isaaclab_progressive_empty_scene_debug.py` with partial JSON stage markers and heartbeat support.

Results:

- `app_launcher_only`: `passed`
- `sim_context_only`: `passed`
- `reset_only`: `timeout`
- `one_step`: `skipped_after_reset_timeout`
- `twenty_step`: `skipped_after_reset_timeout`

The current empty-scene gate status is `blocked_at_reset`. Go2 normalization/import, P5, P6, and training remain skipped.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Reset Variant Debug

The P4.1.7 reset isolation gate found that the reset hang is variant-sensitive. CUDA/default reset paths still hang at `before_reset`; camera removal, render suppression, and app warmup do not change that behavior. The CPU device variant reaches `after_reset`, but one-step confirmation is still pending because WSL exec became unavailable after the CPU reset run.

Current empty-scene gate status: `reset_passed_step_unconfirmed_wsl_exec_unavailable`.

## P4.1.8 CPU Step Confirmation

The CPU device empty-scene path now reaches finite stepping:

- `cpu_device_reset` with `--num_steps 1`: reset and one step passed.
- `cpu_device_reset` with `--num_steps 20`: reset and twenty steps passed.
- Both runs hung at `simulation_app.close()` with `close_called=true`, `close_returned=false`.
- Cleanup was controlled by `timeout -k`; no exact matching debug-script process remained.

Current empty-scene gate status: `cpu_steps_passed_shutdown_hang_controlled`.

Next runtime task: shutdown/cleanup gate before Isaac-based Go2 import. Pure Go2 normalization may proceed as asset processing only.
