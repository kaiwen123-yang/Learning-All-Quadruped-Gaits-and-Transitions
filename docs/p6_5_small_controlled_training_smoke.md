# P6.5 Small Controlled Training Smoke

Status: `passed`.

The P6.5 smoke used a dedicated parent/child wrapper:

- task: `AllGaits-Go2-RL-Smoke-v0`
- backend: `rsl_rl` / `OnPolicyRunner`
- environments: `1`
- iterations: `1`
- device: `cpu`
- headless: `true`
- no video
- no online wandb
- timeout: `1800s`

Result: `p6_5_training_loop_started_and_exited`.

The trainer forced a `model_0.pt` checkpoint. The wrapper moved it out of the
run directory into ignored workspace storage under
`checkpoints/training_smoke/`; it must not be committed.

training loop smoke only, no learning/performance claim.

This result only proves a tiny training loop can start and exit. It does not
prove locomotion, gait learning, COT, convergence, performance, or AllGaits
paper reproduction. It is not strict reproduction and is not safe for real robot
deployment.
