# P6.3 Joint Reorder Runtime Validation

Runtime commands use Go2 control order:

`FR, FL, RR, RL`, each `hip, thigh, calf`.

The normalized URDF raw movable order remains:

`FL, FR, RL, RR`, each `hip, thigh, calf`.

Required reorder:

`[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`

P6.3 validates Isaac runtime `joint_names` before issuing every command-mode smoke. Parent result JSON records `joint_order_validated=true` for neutral hold, tiny perturbation, single gait, and all-gait snapshot smokes.
