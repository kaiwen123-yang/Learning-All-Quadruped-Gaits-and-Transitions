# P6.2 Command Safety Limits

Status: `passed`

Safety gates added in P6.2:

- URDF joint hard limits required for all 12 movable joints.
- Conservative margin from hard limits: `0.05 rad`.
- Max joint target delta from nominal for offline dry-run: `0.15 rad`.
- Max pattern-derived foot delta radius: `0.015 m`.
- Nominal pose: `[0.0, 0.8, -1.5]` per leg.

The CPG-to-IK dry-run stayed within these limits for all 9 gait templates. The
Isaac joint target smoke applied only a neutral position target, not a gait
trajectory.

No real robot command is allowed by this safety gate.

## P6.3 Runtime Delta Cap

P6.3 adds a stricter runtime command cap: `max_runtime_joint_delta_rad=0.03`.
If offline `q_des` exceeds this cap, runtime commands must use
`q_cmd = q_neutral + alpha * (q_des - q_neutral)`.
