# P6.5 No Performance Claim Boundary

P6.5 is a runtime smoke only.

Allowed statement:

- A 1-env / 1-iteration RSL-RL training loop started and exited under CPU-only
  parent/child isolation.

Forbidden statements:

- performance improved;
- convergence occurred;
- gait learning occurred;
- COT was reproduced or validated;
- AllGaits paper figures were reproduced;
- paper-scale training was run;
- strict reproduction was achieved;
- the result is safe for a real Go2 robot.

The original AllGaits paper uses Isaac Gym + PhysX + Unitree Go1 + PPO with
4096 parallel Go1 environments. This project remains an Isaac Lab + Go2
engineering port.
