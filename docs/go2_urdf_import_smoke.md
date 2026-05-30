# Go2 URDF Import Smoke

Generated: 2026-05-30

## Status

`skipped_empty_scene_headless_failed`

The Go2 URDF import / USD conversion smoke was not attempted because the Isaac Lab empty-scene headless gate failed first on missing Python dependencies.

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

The updated smoke script will use the official `isaaclab.sh -p scripts/tools/convert_urdf.py ... --headless` path only after empty-scene headless passes.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_eula_retry_report.md`
- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_eula_retry_result.json`
- `$WORKSPACE_ROOT/logs/go2_urdf_import_smoke_eula_retry.log`
