# Isaac Lab CPU Shutdown Cleanup Policy

Status: `process_isolated_controlled_termination_required`

P4.1.9 establishes the current policy for CPU-only Isaac Lab empty-scene smoke tests. This is an engineering port runtime policy, not strict reproduction and not a training policy.

## Evidence

The process-isolated child completed CPU reset and 20 steps using `SimulationCfg(device="cpu")`, wrote JSON immediately after stepping, and then entered the known close hang. The parent process created a separate process group for the child, waited for the child JSON, allowed a close wait window, then terminated only the child process group.

Result:

- `child_json_written=true`
- `reset_success=true`
- `step_count_completed=20`
- `close_returned=false`
- `parent_terminated_child=true`
- `leftover_process_absent=true`
- `classification=process_isolated_cpu_smoke_passed_controlled_termination`

## Policy

CPU-only Isaac Lab smoke tests may be run only through parent/child process isolation with bounded timeout cleanup. A successful runtime smoke must record step success before close, then prove the parent cleanup left no exact child process behind.

Clean close is still unresolved. This policy does not permit long-running simulation, training, paper-scale claims, or real robot control.

## Go2 Implication

Isaac-based Go2 import can be considered only under this parent/child isolation and timeout policy, or after a separate clean-close fix. Pure Go2 URDF normalization is allowed because it is file-level asset processing and does not start Isaac runtime.

## Boundaries

- No dependency repair.
- No package install.
- No GPU reset variant.
- Isaac-based Go2 import is allowed only under parent/child isolation after P4.3.
- USD conversion artifacts must stay outside Git.
- No P5/P6.
- No training.
- No paper reproduction claim.

## P4.3 Go2 Import Application

P4.3 applied this policy to the Go2 URDF import/USD/spawn smoke. The child reached USD conversion, asset spawn, CPU reset, and one CPU step, then hung at close. The parent terminated only the child process group and found no leftover matching process.

Current policy status: `process_isolated_controlled_termination_required`.
# 2026-05-31 P5/P6 update

P5.1 reused the CPU parent/child shutdown policy. The Go2 asset reset/step smoke
completed five CPU steps, wrote JSON before close, and required parent
termination because the child reached `before_close` with `close_called=true` and
`close_returned=false`.

## 2026-05-31 P6.1 update

No new Isaac runtime command was launched. Clean close remains unresolved and
controlled parent/child termination remains required.

## 2026-05-31 P6.2 update

P6.2 confirmed the same shutdown behavior for a neutral Go2 joint position target
smoke. Useful runtime evidence was written before close; `close_returned=false`;
the parent terminated the child process group; cleanup passed.

## 2026-05-31 P6.3 update

The commanded reset/step smokes wrote result JSON before close and were
classified as passed with controlled termination. Clean close remains unresolved.
## P6.4 Follow-On

The P6.4 official Cartpole smoke and AllGaits-Go2 RL env smoke both completed their bounded work, but Isaac telemetry helper processes could remain after the runtime command. P6.4 cleaned only the exact telemetry PIDs produced by the smoke runs and did not kill unrelated processes.

The AllGaits-Go2 RL env child still did not return from `simulation_app.close()`. The parent process group termination policy remains required.
# P6.4.1 Follow-On

P6.4.1 keeps parent/child isolation for DirectRLEnv reset/step. Because WSL command execution was unavailable, no new Isaac child was launched and no close-hang behavior was exercised in this run.
