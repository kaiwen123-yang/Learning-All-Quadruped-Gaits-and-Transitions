---
title: Go2 URDF Asset Audit
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [allgaits, go2, urdf, asset-audit]
source: reports/go2_urdf_asset_audit.md
status: done_with_config_risk
---

# Go2 URDF Asset Audit

The provided archive passed the stdlib asset audit.

- SHA256: `690d6863813cd2854c90e0afef3cc8102e3613c91e8f53e4850b85be916852c5`
- Main URDF: `GO2_URDF/urdf/go2_description.urdf`
- Links: 29
- Joints: 28
- Revolute joints: 12
- Fixed joints: 16
- Missing meshes: 0
- Package license: BSD

Risk: config YAML contains `Fl_thigh_joint`, but the URDF joint is `FL_thigh_joint`.

## Related

[[AllGaits_2411_04787v1]] [[Strict_IsaacGym_Reproduction_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Engineering_Port_Route]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Import_Smoke]] [[CPG_Rhythm_Generation]] [[Gait_Coupling_Matrices]] [[Pattern_Formation]] [[MDP_Action_Observation_Reward]] [[PPO_Training_Setup]]
