# Go2 URDF Asset Audit

Generated: 2026-05-30

## Inputs

- Original zip: `/mnt/c/Users/ykw/Desktop/Go2_URDF.zip`
- Archived zip: `$WORKSPACE_ROOT/external/assets/go2_urdf/Go2_URDF.zip`
- Unpack root: `$WORKSPACE_ROOT/external/assets/go2_urdf/unpacked`
- Main URDF: `GO2_URDF/urdf/go2_description.urdf`
- Mesh directory: `GO2_URDF/dae/`
- SHA256: `690d6863813cd2854c90e0afef3cc8102e3613c91e8f53e4850b85be916852c5`

The archive and unpacked asset live under `WORKSPACE_ROOT/external` and must not be committed.

## Audit Result

- Robot name: `go2_description`
- Links: 29
- Joints: 28
- Revolute / movable joints: 12
- Fixed joints: 16
- Transmissions: 0
- Package license: BSD
- Sensor links: `imu`, `radar`
- Sensor joints: `imu_joint`, `radar_joint`

All expected 12 movable joints are present:

```text
FR_hip_joint, FR_thigh_joint, FR_calf_joint
FL_hip_joint, FL_thigh_joint, FL_calf_joint
RR_hip_joint, RR_thigh_joint, RR_calf_joint
RL_hip_joint, RL_thigh_joint, RL_calf_joint
```

Geometry:

- Unique mesh URIs: 7
- Visual mesh refs: 17
- Collision mesh refs: 0
- Collision primitives: 5 boxes, 17 cylinders, 5 spheres
- Missing mesh files: 0

Inertial:

- Complete inertial links: 21
- Missing inertial links: calf-lower auxiliary links only (`FL/FR/RL/RR_calflower`, `FL/FR/RL/RR_calflower1`)

## Config Risk

`GO2_URDF/config/joint_names_go2_description.yaml` contains `Fl_thigh_joint`, but the URDF joint is `FL_thigh_joint`.

This is a real case-sensitivity risk for any downstream loader that consumes the config YAML. The URDF itself is not modified in this round.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_asset_audit.json`
- `$WORKSPACE_ROOT/reports/go2_urdf_asset_audit.md`
- `$WORKSPACE_ROOT/logs/go2_urdf_asset_audit.log`
