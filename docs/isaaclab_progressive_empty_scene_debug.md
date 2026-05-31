# Isaac Lab Progressive Empty Scene Debug

Generated: 2026-05-31

## Purpose

P4.1.6 isolates the P4.1.5 finite empty-scene timeout by running progressively larger Isaac Lab headless stages:

1. `app_launcher_only`
2. `sim_context_only`
3. `reset_only`
4. `one_step`
5. `twenty_step`

Each mode writes partial JSON before every blocking call and prints flushed stage markers. This gate does not run Go2 import, USD conversion, P5/P6, training, or real robot control.

## Results

- AppLauncher-only: `passed`
- SimulationContext-only: `passed`
- Reset-only: `timeout`
- One-step: `skipped_after_reset_timeout`
- Twenty-step: `skipped_after_reset_timeout`
- Last successful stage: `after_sim_context`
- Current blocker stage: `reset`
- Empty scene gate status: `blocked_at_reset`

## Evidence

The reset-only result wrote:

- `before_app_launcher`
- `after_app_launcher`
- `before_sim_imports`
- `after_sim_imports`
- `before_sim_context`
- `after_sim_context`
- `before_reset`

It did not write `after_reset`. The reset log then reported PhysX GPU pipeline fallback warnings and timed out.

Reports:

- `$WORKSPACE_ROOT/reports/empty_scene_debug/app_launcher_only_result.json`
- `$WORKSPACE_ROOT/reports/empty_scene_debug/sim_context_only_result.json`
- `$WORKSPACE_ROOT/reports/empty_scene_debug/reset_only_result.json`
- `$WORKSPACE_ROOT/reports/empty_scene_debug/progressive_empty_scene_debug_summary.md`

## Interpretation

P4.1.6 disproves AppLauncher startup and SimulationContext construction as the current blocker. The current blocker is `sim.reset()` in a headless empty scene under this Isaac Lab/Isaac Sim/WSL/GPU setup.

The official `create_empty.py` timeout is still not a pass. It remains an engineering-port empty-scene blocker until reset can complete and a finite step/close sequence passes.

## Next Step

Run a focused reset debug gate. Candidate topics:

- PhysX GPU pipeline fallback at reset;
- reset timeout behavior under headless mode;
- lower-level Isaac Sim reset diagnostics;
- memory/driver/headless interaction.

Do not run Go2 normalization/import until the empty-scene gate passes.
## P4.1.7 Follow-up

P4.1.7 narrowed the P4.1.6 reset blocker. Default CUDA reset, no-camera reset, no-render reset, and warmup-then-reset all stopped at `before_reset` with PhysX GPU solver and broadphase fallback warnings. `SimulationCfg(device="cpu")` reached `after_reset`, then entered the already-known headless close path where `close_called=true` and `close_returned=false`.

The empty-scene gate is not marked passed yet because the required CPU one-step confirmation was not run after WSL exec became unavailable. Current status: `reset_passed_step_unconfirmed_wsl_exec_unavailable`.
