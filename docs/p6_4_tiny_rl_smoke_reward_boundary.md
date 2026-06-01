# P6.4 Tiny RL Smoke Reward Boundary

This file mirrors `docs/p6_4_rl_reward_boundary.md` for the P6.4 report checklist.

The P6.4 reward is smoke-only. It validates finite reward plumbing for a bounded reset/step loop and does not reproduce the AllGaits paper reward. It does not measure locomotion quality, energy efficiency, COT, convergence, or gait learning.

Any successful runtime or future micro-training smoke would only prove that a tiny constrained loop can start. It would not reproduce the paper experiments and would not be safe for real robot deployment.
