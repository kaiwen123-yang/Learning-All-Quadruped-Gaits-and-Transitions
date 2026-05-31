# Isaac Lab Empty Scene Timeout Interpretation

Generated: 2026-05-31

## Scope

This note covers the P4.1.5 interpretation gate for the official Isaac Lab empty-scene tutorial:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 180s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

The result is not treated as a successful shutdown test, because the official tutorial is designed to keep stepping while the application is running.

## Official Script Behavior

The local Isaac Lab tutorial `scripts/tutorials/00_sim/create_empty.py`:

- creates `AppLauncher`;
- creates `SimulationContext`;
- calls `sim.reset()`;
- prints setup completion;
- enters `while simulation_app.is_running(): sim.step()`;
- calls `simulation_app.close()` only after the loop exits.

Therefore, a bounded timeout after clean startup can be expected for this tutorial. It must be disambiguated with a finite-step script that explicitly closes the app.

## Previous Longrun Classification

Previous status:

`empty_scene_headless_timeout_after_startup_needs_manual_review`

P4.1.5 pre-finite classification:

`clean_start_timeout_candidate`

Evidence:

- The prior wrapper result returned timeout code `124`.
- The log reached AppLauncher/headless kit loading and SimulationContext-related output.
- No fatal marker was found for `Traceback`, `ModuleNotFoundError`, `ImportError`, `CUDA error`, `segmentation fault`, `core dumped`, `Killed`, `OOM`, `failed`, or `error`.
- The wrapper did not capture the exact `[INFO]: Setup complete` line.

## Required Confirmation

The official timeout is only reclassified as `clean_start_timeout_not_failure` if the finite shutdown smoke passes:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 180s ./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_empty_scene_finite_shutdown.py \
  --headless \
  --num_steps 20 \
  --dt 0.01 \
  --output-json "$CANONICAL_WORKSPACE_ROOT/reports/isaaclab_finite_empty_scene_shutdown_result.json"
```

Success requires `reset_success=true`, `step_count_completed=20`, `close_called=true`, exit code `0`, and no leftover process from the finite script.

## Boundaries

- No dependency repair is part of this interpretation unless a new runtime log gives metadata-confirmed missing dependency evidence.
- No Go2 asset import is allowed before finite empty-scene shutdown passes.
- No RL run, paper-scale claim, strict reproduction claim, performance claim, convergence claim, or real-robot claim is made.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Update

The progressive empty-scene debug gate narrowed the blocker:

- AppLauncher-only: `passed`
- SimulationContext-only: `passed`
- Reset-only: `timeout`
- One-step: `skipped_after_reset_timeout`
- Twenty-step: `skipped_after_reset_timeout`

The official timeout is no longer merely an unknown startup timeout. It is currently classified as `blocked_at_reset` for the engineering-port empty-scene gate. It is not reclassified as `clean_start_timeout_not_failure` because reset did not complete and no finite step/close sequence passed.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
