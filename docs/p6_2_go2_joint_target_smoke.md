# P6.2 Go2 Joint Target Smoke

Status: `passed_controlled_termination`

The optional Isaac-based joint target smoke ran under the approved runtime
policy:

- CPU-only `SimulationCfg(device="cpu")`.
- Parent/child process isolation.
- Timeout bounded.
- Go2 USD at `/World/Go2`.
- Runtime joint order validated against the expected 12 Go2 joints.
- Neutral joint position target applied.
- Step count completed: `5`.
- `simulation_app.close()` did not return; parent terminated only the child
  process group.
- No leftover joint-target smoke process remained.

Classification:

`go2_joint_target_smoke_passed_controlled_termination`

This is not a walking, training, convergence, performance, or real-robot safety
result.

## P6.3 Follow-up

P6.3 extends the P6.2 neutral target smoke to staged commanded reset/step smokes:
neutral hold, tiny perturbation, one `trot` command snapshot, and 9 one-step gait
snapshots. Clean close remains unresolved; controlled parent termination is still
required.
