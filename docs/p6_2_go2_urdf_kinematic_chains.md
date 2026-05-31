# P6.2 Go2 URDF Kinematic Chains

Status: `audit_passed`

The normalized Go2 URDF exposes four 3-DOF leg chains:

- `FR`: `FR_hip_joint -> FR_thigh_joint -> FR_calf_joint -> FR_foot_joint`.
- `FL`: `FL_hip_joint -> FL_thigh_joint -> FL_calf_joint -> FL_foot_joint`.
- `RR`: `RR_hip_joint -> RR_thigh_joint -> RR_calf_joint -> RR_foot_joint`.
- `RL`: `RL_hip_joint -> RL_thigh_joint -> RL_calf_joint -> RL_foot_joint`.

Joint axes:

- Hip joints: `+X`.
- Thigh joints: `+Y`.
- Calf joints: `+Y`.

Joint limits are present for all 12 movable joints. Rear thigh limits differ
from front thigh limits and must remain leg-specific.

The normalized URDF raw movable order remains:

`FL_hip, FL_thigh, FL_calf, FR_hip, FR_thigh, FR_calf, RL_hip, RL_thigh, RL_calf, RR_hip, RR_thigh, RR_calf`

The required control-order reorder is:

`[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`

Report: `$WORKSPACE_ROOT/reports/p6_2/go2_kinematic_chain_audit.md`.
