# P5 CPU Parent/Child Runtime Policy

## 2026-05-31 status

- CPU simulation path: required for Isaac runtime smokes
- parent/child isolation: required
- timeout: required
- GPU reset path: unresolved
- clean `simulation_app.close()`: unresolved for Go2 smokes

All Isaac Lab runtime commands in this port must run through a bounded parent
process that starts a child process group, waits for a child JSON result, and
terminates only that child group if `close()` hangs after the useful result is
written.

This policy is based on the P4.3 gate and the P5.1 Go2 asset reset/step smoke:
CPU reset and step passed, but the child still required controlled parent
termination after `close_called=true` and `close_returned=false`.

## 2026-05-31 P6.1 update

P6.1 did not run Isaac runtime or trainer commands. The policy remains mandatory
for any future runtime smoke.

## 2026-05-31 P6.2 update

The Go2 joint target smoke reused this policy. The child completed spawn, reset,
joint order validation, neutral position target application, and five CPU steps.
It then hung at `simulation_app.close()`, so the parent terminated only the child
process group. No leftover child process remained.

## 2026-05-31 P6.3 update

The P6.3 commanded reset/step smokes also require this policy. Passing smokes
used controlled parent termination because `simulation_app.close()` still did
not return.
## P6.4 Follow-On

P6.4 continues to require CPU-only parent/child isolation. The RL env smoke child writes JSON before `simulation_app.close()`, and the parent terminates the child process group when close does not return. This remains the approved cleanup path until Isaac Lab shutdown returns cleanly.
# P6.4.1 Follow-On

Trainer-compatible reset/step smoke remains under the same CPU-only parent/child timeout policy. In this run it was skipped because WSL command execution was unavailable; no runtime bypass was used.
