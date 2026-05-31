# P5 IK/PD Control Boundary

## 2026-05-31 status

- status: not_implemented
- scope: documented boundary only
- sends_joint_commands: false
- training_claim: false
- real_robot_control: false

The current AllGaits-Go2 adapter stops at CPG dry-run foot trajectory summaries.
`pattern_formation.py` produces 2D `[x, z]` foot targets only. There is no
validated 3D foot target transform, Go2 leg-frame geometry, IK solver, joint
limit gate, or runtime PD controller that maps those targets to the 12 Go2
joints.

Until those pieces are implemented and tested separately, the adapter must not
send joint position, velocity, torque, or impedance commands to Isaac Lab or to a
real robot.

## 2026-05-31 P6.1 update

`no_ik_pd_command_path=true` remains the controlling gate. AllGaits-Go2
micro-training was skipped in P6.1 for this reason.
