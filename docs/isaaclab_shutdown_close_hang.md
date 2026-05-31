# Isaac Lab Shutdown Close Hang

Status: open

`simulation_app.close()` does not return in the current headless Isaac Lab empty-scene checks. This has now been observed after:

- AppLauncher-only close.
- SimulationContext-only close.
- CPU reset-only close.
- CPU one-step close.
- CPU twenty-step close.

In P4.1.8, both CPU step checks reached `after_step` before entering `before_close`. External `timeout -k` terminated the process and cleanup scans found no exact leftover `test_isaaclab_reset_variants.py.*cpu_device_reset` process.

## Classification

`close_hang_controlled`

The close hang is independent of CPU reset/step success, but it blocks moving directly to Isaac-based Go2 import. The next runtime gate should isolate shutdown behavior and define an accepted cleanup policy.

## Boundary

This is an Isaac Lab engineering port runtime issue. It is not a training result, not a paper reproduction result, and not a real-robot-safe state.

## P4.1.9 Policy Update

P4.1.9 confirmed a controlled cleanup policy. The child process completes CPU reset and 20 steps, writes JSON before close, and then hangs in `simulation_app.close()`. The parent process terminates only the child process group and verifies no exact child process remains.

Current shutdown policy: `process_isolated_controlled_termination_required`.

Clean close remains unresolved.
