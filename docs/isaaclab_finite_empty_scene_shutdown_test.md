# Isaac Lab Finite Empty Scene Shutdown Test

Generated: 2026-05-31

## Purpose

The official Isaac Lab `create_empty.py` tutorial uses an unbounded `while simulation_app.is_running()` loop. P4.1.5 adds a bounded local script to test whether Isaac Lab can headlessly launch, create `SimulationContext`, reset, step a fixed number of times, and explicitly close the app.

Script:

```bash
scripts/test_isaaclab_empty_scene_finite_shutdown.py
```

Static test:

```bash
tests/test_isaaclab_finite_shutdown_script_static.py
```

## Command

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 180s ./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_empty_scene_finite_shutdown.py \
  --headless \
  --num_steps 20 \
  --dt 0.01 \
  --output-json /mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/reports/isaaclab_finite_empty_scene_shutdown_result.json
```

## Result

Status:

`failed`

Failure type:

`finite_empty_scene_timeout`

Observed fields:

- `reset_success=false`
- `step_count_completed=0`
- `close_called=false`
- runtime JSON written by script: `false`
- leftover process after WSL recovery: `false`

The log reached AppLauncher and SimulationContext-related output, then did not reach the finite setup-complete marker or write JSON before the bounded command exceeded the available window.

## Interpretation

The previous official `create_empty.py` timeout remains `clean_start_timeout_candidate` from the log audit, but it is not reclassified as `clean_start_timeout_not_failure` because the finite shutdown script did not pass.

P4.1.5 official timeout reinterpretation:

`still_unknown`

## Gate Effects

- Go2 URDF normalization: `skipped_finite_empty_scene_failed`
- Go2 URDF import/USD smoke: `skipped_finite_empty_scene_failed`
- P5 skeleton: `skipped_go2_gate_not_reached`
- P6 training smoke: `skipped_this_round`

## Safety Boundary

No dependency repair, package install, shell profile edit, Go2 import, USD conversion, task registration, RL run, viewer run, real robot control, performance claim, convergence claim, paper reproduction claim, or strict reproduction claim was made in this gate.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Follow-Up

The progressive debug script isolated the P4.1.5 failure further:

- AppLauncher returned.
- SimulationContext construction returned.
- `sim.reset()` timed out after the `before_reset` marker.

The finite empty-scene shutdown gate remains failed, now specifically `blocked_at_reset`.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
