# P7 Evaluation Logging Harness

Status: `planned_not_run`

The P7 harness remains the next runtime-safe evaluation/logging layer once WSL execution is healthy.

Planned metrics:

- observation finite rate
- reward finite rate
- action clip fraction
- action min/max
- commanded joint target delta max
- joint limit margin min
- termination counts
- reset count
- step count
- elapsed wall time
- CPU memory snapshot
- checkpoint load status
- inference rollout status

Boundary:

- P7 is an evaluation/logging smoke harness.
- It is not policy quality validation.
- It is not locomotion performance validation.
- It is not convergence validation.
- It is not gait learning evidence.
- It is not COT reproduction.

Runtime policy once unblocked:

- CPU-only.
- Parent/child isolation.
- Timeout bounded.
- No optimizer update.
- No checkpoint creation.
- No video.
- Rollout steps bounded to at most 100 for the smoke gate.
