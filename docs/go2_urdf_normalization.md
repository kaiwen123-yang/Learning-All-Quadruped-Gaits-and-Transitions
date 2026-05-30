# Go2 URDF Normalization

Generated: 2026-05-31

## Status

`skipped_empty_scene_headless_missing_next_dependency`

Go2 URDF normalization was not run in P4.1.3 because the empty-scene headless gate failed first on the next missing Isaac Lab dependency, `hid`.

The original URDF archive and unpacked source were not modified.

## Planned Normalization

The generated normalized copy remains planned at:

```bash
$WORKSPACE_ROOT/external/assets/go2_urdf/normalized/go2_description_normalized.urdf
```

Normalization goals:

- Rewrite `package://go2_description/dae/...` mesh references to local generated-copy paths.
- Copy the DAE meshes used by the URDF into the normalized asset directory.
- Preserve URDF joint names.
- Preserve AllGaits-to-Go2 mapping: `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Record the known config issue: `Fl_thigh_joint` should be `FL_thigh_joint`.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_normalization_after_prettytable_headless_pass_report.md`
- `$WORKSPACE_ROOT/logs/go2_urdf_normalization_after_prettytable_headless_pass.log`

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

- Skipped in this run because empty-scene headless did not pass. Previous Go2 audit remains 29 links, 28 joints, 12 revolute, 16 fixed.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
