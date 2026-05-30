# Go2 URDF Import Smoke

Generated: 2026-05-30

## Status

`skipped`

The Go2 URDF import / USD conversion smoke was not attempted because Isaac Lab / Isaac Sim install and empty-scene headless were blocked before install by the WSL memory preflight.

## Preconditions Before Retry

1. WSL memory raised to at least the official Isaac Sim minimum.
2. `allgaits-isaaclab-py311` created with Python 3.11.
3. Isaac Lab `v2.3.2` installed through the official wrapper.
4. Torch `cu128` Blackwell smoke passes.
5. Isaac Lab empty scene headless passes.

## Asset State

Go2 URDF parsing, mesh resolution, and 12-joint mapping are complete at the stdlib level. No original URDF file was modified.

Known import risks:

- `package://go2_description/dae/...` path handling may need normalization or importer search-path configuration.
- Missing inertials on auxiliary calf-lower links may or may not matter for the importer.
- The config YAML contains `Fl_thigh_joint` instead of `FL_thigh_joint`.
- Isaac Sim URDF importer API must be selected from official docs for the installed version.

Reports:

- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_report.md`
- `$WORKSPACE_ROOT/reports/go2_urdf_import_smoke_result.json`
- `$WORKSPACE_ROOT/logs/go2_urdf_import_smoke.log`
