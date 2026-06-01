# P6.4 RL Reward Boundary

Status: `done`.

The P6.4 reward is a smoke-only finite-value reward for trainer-loop and reset/step sanity. It is not the AllGaits paper reward, not a locomotion-quality metric, not a COT metric, and not evidence of gait learning or convergence.

Reward components:

- small alive marker
- step progress marker
- action regularization
- command safety penalty
- conservative joint limit penalty

The reward only checks that a bounded `a=[mu, omega] in R^8` command can pass through the P6.3 command path, produce finite observations and rewards, and terminate safely under fixed-horizon or safety-failure conditions.

Non-finite inputs return a finite placeholder reward and mark the reward invalid so NaN values do not enter trainer buffers.

Forbidden interpretations:

- no paper reward reproduction
- no performance claim
- no convergence claim
- no gait learning claim
- no COT claim
- no real robot safety claim
