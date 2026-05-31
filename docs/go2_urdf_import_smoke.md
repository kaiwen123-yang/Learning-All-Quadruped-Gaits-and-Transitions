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

<!-- P4_3_GO2_IMPORT_USD_CPU_ISOLATED:START -->

## P4.3 Isaac-Based Go2 Import/USD CPU-Isolated Smoke

Status: `passed_cpu_parent_child_one_step`

P4.3 used the normalized Go2 URDF and the Isaac Lab CPU-only parent/child shutdown policy. This was an engineering-port asset smoke only, not strict reproduction and not locomotion validation.

Result:

- Normalized URDF: `/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`
- Mesh check: `17` mesh references, `[]` missing meshes.
- Movable joints: `12`.
- Importer method: official Isaac Lab `UrdfConverter` / `UrdfConverterCfg`, backed by `isaacsim.asset.importer.urdf`.
- Importer commands found locally: `URDFCreateImportConfig`, `URDFParseFile`, `URDFImportRobot`.
- USD conversion: `passed`.
- Asset spawn: `passed` at `/World/Go2`.
- CPU reset: `passed`.
- CPU step smoke: `1` step passed.
- Shutdown: `close_called=true`, `close_returned=false`; parent terminated only the child process group.
- Cleanup: `leftover_process_absent=true`.

USD output was written outside Git at:

```text
/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/external/assets/go2_urdf/usd/go2_description_normalized_imported.usd
```

Do not commit USD, DAE, Go2 archives, Isaac caches, runs, videos, checkpoints, or external IsaacLab content.

Leg mapping remains `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`. Known Go2 config issue remains `Fl_thigh_joint -> FL_thigh_joint`.

Reports:

- `$WORKSPACE_ROOT/reports/go2_import_debug/urdf_importer_api_inspection.md`
- `$WORKSPACE_ROOT/reports/go2_import_debug/go2_urdf_import_parent_result.json`
- `$WORKSPACE_ROOT/reports/go2_import_debug/go2_urdf_import_child_result.json`
- `$WORKSPACE_ROOT/reports/go2_import_debug/go2_import_usd_smoke_summary.md`

<!-- P4_3_GO2_IMPORT_USD_CPU_ISOLATED:END -->
# 2026-05-31 P5/P6 update

The P5.1 smoke did not reconvert the URDF. It consumed the existing imported USD
from the P4.3 gate and verified that the asset can still spawn, reset, and step
under CPU parent/child isolation.
