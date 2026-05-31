# P4.1.8 Isaac Lab CPU Step Confirmation Gate

Status: `cpu_steps_passed_shutdown_hang_controlled`

This gate confirms the Isaac Lab empty-scene CPU-device reset and step path only. It does not repair dependencies, install packages, import Go2, convert USD, create P5/P6 skeletons, or run training. This remains an Isaac Lab engineering port diagnostic, not strict reproduction.

## Result

The CPU device variant uses `SimulationCfg(device="cpu")`.

| Check | Result |
|---|---|
| CPU one-step reset | passed |
| CPU one-step step count | `1` |
| CPU one-step close | `close_called=true`, `close_returned=false` |
| CPU twenty-step reset | passed |
| CPU twenty-step step count | `20` |
| CPU twenty-step close | `close_called=true`, `close_returned=false` |
| Cleanup | controlled by `timeout -k`, no exact leftover debug-script process |
| WSL exec after tests | `WSL_EXEC_OK` |

Final empty-scene gate status:

`cpu_steps_passed_shutdown_hang_controlled`

## Interpretation

CPU reset and stepping are confirmed for the finite empty scene. The remaining blocker is shutdown: `simulation_app.close()` does not return in bounded time, even after successful stepping. This is separate from reset/step success and must be handled before any Isaac-based Go2 import smoke.

GPU reset remains unresolved and blocked at reset after PhysX GPU solver and broadphase fallback warnings.

## Next Gate

Run a shutdown/cleanup gate before Isaac-based Go2 import. Pure Go2 URDF normalization can be allowed next because it is asset processing and does not require Isaac Sim shutdown. Any Isaac-based import or spawn smoke must use CPU-only constraints and wait for a cleanup policy.

## P4.1.9 Follow-up

The cleanup policy is now documented as `process_isolated_controlled_termination_required`. Future CPU-only Isaac smoke must run through a parent/child runner that writes step-success JSON before close and lets the parent terminate the child process group if close hangs.

## Boundaries

- No dependency repair.
- No package install.
- No Go2 import.
- No USD conversion.
- No P5 or P6 work.
- No training.
- No real robot control.
- No performance, convergence, paper reproduction, strict reproduction, or safety claim.
