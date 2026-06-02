# P8 Small Controlled Training Smoke

Status: `skipped_readiness_false`

P8 was skipped because WSL command execution was unavailable, so the P8 readiness gate was false.

The planned staged policy remains:

- P8-A: `num_envs=1`, `max_iterations=3`, `timeout<=2400s`.
- P8-B: optional after P8-A passes, `num_envs=1`, `max_iterations=10`, `timeout<=3600s`.
- P8-C: optional alternative only if explicit runtime config supports it, `num_envs<=2`, `max_iterations<=3`, `timeout<=3600s`.

This round used:

- maximum `num_envs`: 0
- maximum iterations: 0
- optimizer/PPO updates: 0
- checkpoints created: 0

P8, if later run, may only be reported as small controlled training-loop smoke. It must not be reported as performance, convergence, gait learning, COT, paper reproduction, strict reproduction, or real robot safety evidence.
