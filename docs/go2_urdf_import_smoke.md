# Go2 URDF Import Smoke

Generated: 2026-05-31

## Status

`skipped_empty_scene_headless_missing_next_dependency`

The Go2 URDF import / USD conversion smoke was not attempted because empty-scene headless failed first on missing `hid`.

## Asset State

Go2 URDF parsing, mesh resolution, and 12-joint mapping are complete at the stdlib audit level. No original URDF file was modified.

Confirmed mapping:

```text
FR->FR, FL->FL, HR->RR, HL->RL
```

Known Go2 config issue:

```text
Fl_thigh_joint should be FL_thigh_joint
```

The official converter for this checkout remains:

```bash
$WORKSPACE_ROOT/external/IsaacLab/scripts/tools/convert_urdf.py
```

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_after_prettytable_headless_pass_report.md`
- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_after_prettytable_headless_pass_result.json`
- `$WORKSPACE_ROOT/logs/go2_urdf_import_smoke_after_prettytable_headless_pass.log`

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

- Skipped in this run because empty-scene headless did not pass.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Finite Empty Scene Gate Update

Status:

`skipped_finite_empty_scene_failed`

Reason: the finite Isaac Lab empty-scene shutdown smoke failed with `finite_empty_scene_timeout`, so Go2 URDF import/USD smoke was not run.

No official converter invocation, USD conversion, asset spawn, training, viewer run, or real robot control was attempted. Mapping remains `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`; known config issue remains `Fl_thigh_joint -> FL_thigh_joint`.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_after_finite_empty_scene_report.md`
- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_after_finite_empty_scene_result.json`

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->
