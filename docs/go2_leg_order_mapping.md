# Go2 Leg Order Mapping

Generated: 2026-05-30

## AllGaits Convention

AllGaits code uses:

```python
LEGS = ("FR", "FL", "HR", "HL")
```

That is the internal leg order for gait phase offsets and coupling matrices.

## Go2 Mapping

Go2 URDF uses `R` for rear legs where AllGaits uses `H` for hind legs.

Required mapping:

```text
FR -> FR
FL -> FL
HR -> RR
HL -> RL
```

## Recommended 12-Joint Control Order

```text
FR_hip_joint, FR_thigh_joint, FR_calf_joint,
FL_hip_joint, FL_thigh_joint, FL_calf_joint,
RR_hip_joint, RR_thigh_joint, RR_calf_joint,
RL_hip_joint, RL_thigh_joint, RL_calf_joint
```

## URDF Observed Movable Joint Order

The Go2 URDF lists movable joints in this order:

```text
FL_hip_joint, FL_thigh_joint, FL_calf_joint,
FR_hip_joint, FR_thigh_joint, FR_calf_joint,
RL_hip_joint, RL_thigh_joint, RL_calf_joint,
RR_hip_joint, RR_thigh_joint, RR_calf_joint
```

Therefore control/action/observation tensors must use an explicit reorder layer. The AllGaits-order to observed-URDF-order index map is:

```text
[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]
```

## Risk

Do not rely on raw URDF joint order. Do not rely on the provided config YAML until the `Fl_thigh_joint` casing mismatch is handled.

Reports:

- `$WORKSPACE_ROOT/reports/go2_leg_order_mapping.json`
- `$WORKSPACE_ROOT/reports/go2_leg_order_mapping.md`
