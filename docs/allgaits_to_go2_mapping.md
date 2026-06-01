# AllGaits To Go2 Mapping

Generated: 2026-05-30

## Purpose

This document records the engineering-port mapping between the AllGaits internal CPG/control convention and the user-provided Go2 URDF.

This is part of the Isaac Lab engineering port. It is not evidence of strict paper reproduction, because the paper stack is Isaac Gym + PhysX + Unitree Go1 + PPO.

## Leg Mapping

AllGaits internal order:

```text
[FR, FL, HR, HL]
```

Go2 target mapping:

```text
FR -> FR
FL -> FL
HR -> RR
HL -> RL
```

## Joint Mapping

Internal AllGaits/control order:

```text
FR_hip, FR_thigh, FR_calf,
FL_hip, FL_thigh, FL_calf,
HR_hip, HR_thigh, HR_calf,
HL_hip, HL_thigh, HL_calf
```

Go2 URDF target joints:

```text
FR_hip_joint, FR_thigh_joint, FR_calf_joint,
FL_hip_joint, FL_thigh_joint, FL_calf_joint,
RR_hip_joint, RR_thigh_joint, RR_calf_joint,
RL_hip_joint, RL_thigh_joint, RL_calf_joint
```

## 2026-05-31 P6.3 update

P6.3 runtime commands validated this mapping before applying joint-position
targets. The required raw movable reorder remains
`[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.

## Acceptance Gate

Before P5 task design, the port needs:

- a single explicit joint-name list used for action tensors;
- a single explicit joint-name list used for observations;
- tests that assert the `HR/H... -> RR/RL` mapping;
- a strategy for ignoring or correcting the Go2 YAML `Fl_thigh_joint` typo without mutating the original URDF archive.

## P4.3 Asset Gate Confirmation

The P4.3 CPU-only parent/child Go2 import smoke preserved this mapping:

```text
FR->FR, FL->FL, HR->RR, HL->RL
```

The normalized URDF retained 12 movable Go2 joints and the known config issue remains a recorded issue only: `Fl_thigh_joint -> FL_thigh_joint`.
# 2026-05-31 P5/P6 update

The P5 adapter codifies the fixed mapping `FR->FR`, `FL->FL`, `HR->RR`,
`HL->RL` in `src/allgaits/isaaclab_port/leg_mapping.py` and tests it in
`tests/test_isaaclab_port_leg_mapping.py`.

## 2026-05-31 P6.1 update

The static task metadata keeps the same mapping and does not introduce a command
path.

## 2026-05-31 P6.2 update

The IK/PD command path keeps the same mapping:

```text
FR->FR, FL->FL, HR->RR, HL->RL
```

The runtime joint target smoke validated the Go2 articulation joint order:

```text
FR_hip_joint, FR_thigh_joint, FR_calf_joint,
FL_hip_joint, FL_thigh_joint, FL_calf_joint,
RR_hip_joint, RR_thigh_joint, RR_calf_joint,
RL_hip_joint, RL_thigh_joint, RL_calf_joint
```
## P6.4 Follow-On

P6.4 keeps the same leg and joint mapping:

- AllGaits `FR -> Go2 FR`
- AllGaits `FL -> Go2 FL`
- AllGaits `HR -> Go2 RR`
- AllGaits `HL -> Go2 RL`

The required raw movable joint reorder remains `[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.
# P6.4.1 Follow-On

The trainer-compatible source skeleton preserves the established mapping: `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`, with required raw movable joint reorder `[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.
