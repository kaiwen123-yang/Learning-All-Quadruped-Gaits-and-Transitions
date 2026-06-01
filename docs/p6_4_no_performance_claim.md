# P6.4 No Performance Claim Boundary

P6.4 is an Isaac Lab + Go2 engineering-port trainer/runtime smoke gate. It is not strict AllGaits reproduction.

The original paper route is Isaac Gym + PhysX + Unitree Go1 + PPO, with paper-scale training at 4096 Go1 robots. P6.4 used Isaac Lab + Go2 and only tiny smoke limits.

Any official training smoke or AllGaits-Go2 reset/step smoke only proves that a tiny bounded loop can start under the approved safety policy. It does not prove:

- locomotion
- convergence
- gait learning
- COT
- Fig. 4/5/6/7 reproduction
- paper performance
- real robot safety
- deployment readiness

P6.4 is engineering-port scaffolding only.
# P6.4.1 Addendum

P6.4.1 adds trainer-compatible DirectRLEnv source scaffolding and static checks only. Because WSL command execution was unavailable, trainer-compatible runtime reset/step was skipped. This creates no performance, convergence, gait learning, COT, locomotion quality, paper result, strict reproduction, or real robot safety claim.
