# P6.2 PD Command Path Boundary

Status: `spec_only_plus_position_target_smoke`

The paper control chain uses PD tracking after IK-derived desired joint
positions:

`tau = Kp * (q_des - q) + Kd * (dq_des - dq)`

P6.2 records this formula and provides a local torque preview helper, but it
does not validate a torque-level controller and does not send torque commands in
normal tests.

The Isaac smoke uses a neutral joint position target through Isaac Lab
`Articulation.set_joint_position_target`. That verifies a safe runtime target
path can step, not that the paper torque controller is reproduced.
