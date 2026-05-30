---
title: Issue 20260530 2105 Go2 Config Joint Case Mismatch
created: 2026-05-30T21:10:00+08:00
updated: 2026-05-30T21:10:00+08:00
tags: [issue, go2, urdf, mapping]
source: p4_go2_asset_audit
status: open
---

# Issue 20260530 2105 Go2 Config Joint Case Mismatch

`GO2_URDF/config/joint_names_go2_description.yaml` contains `Fl_thigh_joint`, but the URDF defines `FL_thigh_joint`.

The original URDF archive is not modified. Future port work should handle this through an explicit mapping layer or a normalized copy outside Git.

## Related

[[Go2_URDF_Asset_Audit]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Import_Smoke]]
