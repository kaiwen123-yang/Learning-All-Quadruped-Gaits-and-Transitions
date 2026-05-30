# Go2 URDF Import Smoke

Generated: 2026-05-30

## Status

`skipped_due_to_empty_scene_not_passed`

The Go2 URDF import / USD conversion smoke was not attempted because Isaac Lab import failed on the NVIDIA Omniverse EULA prompt and empty-scene headless did not pass.

## Preconditions Before Retry

1. Resolve Isaac Sim / Omniverse EULA acceptance explicitly.
2. Isaac Lab import passes in `allgaits-isaaclab-py311`.
3. Torch `cu128` Blackwell smoke passes.
4. Isaac Lab empty scene headless passes.

## Asset State

Go2 URDF parsing, mesh resolution, and 12-joint mapping are complete at the stdlib level. No original URDF file was modified.

Known import risks:

- `package://go2_description/dae/...` path handling may need normalization or importer search-path configuration.
- Missing inertials on auxiliary calf-lower links may or may not matter for the importer.
- The config YAML contains `Fl_thigh_joint` instead of `FL_thigh_joint`.
- Isaac Sim URDF importer API must be selected from official docs for the installed version.
- The official converter for the selected checkout is `$WORKSPACE_ROOT/external/IsaacLab/scripts/tools/convert_urdf.py`.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_24g_report.md`
- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_24g_result.json`
- `$WORKSPACE_ROOT/logs/go2_urdf_import_smoke_24g.log`
