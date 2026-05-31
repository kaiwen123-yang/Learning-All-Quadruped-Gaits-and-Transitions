# P6.2 FK/IK Solver

Status: `numeric_dls_ik_passed_offline_tests`

P6.2 uses URDF-driven FK plus damped least-squares numeric IK. Analytic IK is
not used yet because the numeric path directly follows URDF origins and axes and
avoids guessing mirror/sign conventions.

Nominal leg pose:

`[hip, thigh, calf] = [0.0, 0.8, -1.5]`

Validation:

- FK exists for `FR`, `FL`, `RR`, and `RL`.
- FK/IK round-trip tests pass from nominal and small-offset targets.
- The CPG-to-IK dry-run reports max residual about `3.36e-7 m`.

Failure rules:

- IK failure blocks Isaac command smoke.
- Joint limit violation blocks command smoke.
- Any clamp/projection must be reported; no silent command path clamp is allowed.
