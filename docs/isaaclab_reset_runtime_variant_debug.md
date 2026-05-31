# P4.1.7 Isaac Lab Reset Runtime Variant Debug

Status: partial blocker

This gate isolates the P4.1.6 reset hang without changing dependencies, installing packages, importing Go2, creating USD assets, creating P5/P6 skeletons, or running training. It is part of the Isaac Lab engineering port route, not a strict paper reproduction.

## Inputs

- Branch: `repro/isaaclab-reset-runtime-variant-debug`
- Base commit: `796350d`
- Previous blocker: P4.1.6 `reset_only` timed out at `before_reset`.
- Previous last successful stage: `after_sim_context`.
- Known route boundary: strict Isaac Gym remains `blocked_on_torch_sm120`.

## Reset Log Audit

The prior `reset_only` run reached `before_reset` and did not reach `after_reset`. The log immediately after `before_reset` contains PhysX GPU pipeline warnings:

- GPU solver pipeline failed and switched to software.
- GPU broadphase pipeline failed and switched to software.

No `Traceback`, `ModuleNotFoundError`, `ImportError`, `Killed`, OOM marker, segmentation fault, or metadata-confirmed missing dependency was found in the captured reset log.

Current suspected category: `physx_gpu_pipeline_warning`.

## SimulationCfg API Inspection

Local source inspection found safe `SimulationCfg` fields:

- `physics_prim_path`
- `device`
- `dt`
- `render_interval`
- `gravity`
- `enable_scene_query_support`
- `use_fabric`
- `physx`
- `physics_material`
- `render`
- `create_stage_in_memory`
- `logging_level`
- `save_logs_to_file`
- `log_dir`

`PhysxCfg` exposes solver and GPU buffer/capacity fields. No safe direct `SimulationCfg` field was found for `use_gpu_pipeline`, `broadphase`, or `backend`. CPU/non-GPU isolation was therefore tested through `SimulationCfg(device="cpu")`.

## Variant Results

| Variant | Result | Last stage | Notes |
|---|---|---|---|
| `default_reset` | timeout | `before_reset` | CUDA device path, PhysX GPU solver/broadphase fallback warnings. |
| `default_reset_no_camera` | timeout | `before_reset` | Camera skipped; same reset hang pattern. |
| `default_reset_no_render` | timeout | `before_reset` | Render disabled; same reset hang pattern. |
| `warmup_then_reset` | timeout | `before_reset` | App update warmup completed, reset still hung. |
| `cpu_device_reset` | reset passed | `before_close` | `after_reset` reached with `SimulationCfg(device="cpu")`; close called but did not return before timeout. |
| `cuda_device_reset` | not run | `not_run` | WSL exec became unavailable after CPU reset; not run to avoid touching unrelated WSL tasks. |
| `cpu_or_non_gpu_physics_pipeline_reset` | not run | `not_run` | CPU alias not run because WSL exec became unavailable. |

The first successful reset variant is `cpu_device_reset`. One-step confirmation was not run because WSL exec became unavailable after the CPU reset run. Visible WSL client processes belonged to another project, so they were not terminated.

## Gate Status

`empty_scene_gate_status=reset_passed_step_unconfirmed_wsl_exec_unavailable`

The empty-scene gate is not marked as passed. The current evidence supports a CPU reset path, but the required one-step confirmation still needs to be run before the next Go2 asset gate.

## Next Step

When WSL exec is available again, rerun:

```bash
timeout -k 10s 300s ./isaaclab.sh -p "$REPO_ROOT/scripts/test_isaaclab_reset_variants.py" \
  --headless \
  --variant cpu_device_reset \
  --num_steps 1 \
  --dt 0.01 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/reset_debug/first_successful_variant_one_step_result.json"
```

If one-step passes, the next Go2 normalization/import gate can be authorized with CPU-only constraints. GPU reset remains unresolved.

## P4.1.8 Follow-up

P4.1.8 reran the CPU device variant and confirmed both one-step and twenty-step execution:

- CPU one-step: `reset_success=true`, `step_count_completed=1`.
- CPU twenty-step: `reset_success=true`, `step_count_completed=20`.
- Both runs entered `before_close`; `close_called=true`, `close_returned=false`.
- External `timeout -k` controlled cleanup and no exact leftover debug-script process remained.
- WSL exec stayed healthy after the runs and reached `WSL_EXEC_OK`.

Updated empty-scene gate status: `cpu_steps_passed_shutdown_hang_controlled`.

GPU reset remains unresolved.

## Boundaries

- No package install.
- No dependency repair.
- No Go2 import.
- No USD conversion.
- No P5 or P6 work.
- No training.
- No real robot control.
- No performance, convergence, paper-scale, or paper reproduction claim.
