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

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Finite Empty Scene Gate Update

Status:

`skipped_finite_empty_scene_failed`

Reason: the finite Isaac Lab empty-scene shutdown smoke failed with `finite_empty_scene_timeout`, so Go2 URDF normalization was not run.

The original URDF archive, source URDF, DAE meshes, and normalized output directory were not modified in this gate. Mapping remains `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`; known config issue remains `Fl_thigh_joint -> FL_thigh_joint`.

Report:

- `$WORKSPACE_ROOT/reports/go2_urdf_normalization_after_finite_empty_scene_report.md`

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

## P4.1.9 Pure File-Level Normalization

Status: `done_pure_file_level`

P4.1.9 ran pure file-level Go2 URDF normalization. Isaac runtime was not started. No USD conversion or Isaac-based Go2 import was attempted.

Result:

- Status: `passed`
- Normalized URDF: `/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`
- Original URDF modified: `false`
- Movable joints: `12`
- Missing expected movable joints: `[]`
- Missing meshes: `[]`
- Mesh references were rewritten from `package://go2_description/dae/...` to local `dae/...` paths in the normalized copy.

Leg mapping:

- `FR->FR`
- `FL->FL`
- `HR->RR`
- `HL->RL`

Known Go2 config issue remains:

- `Fl_thigh_joint` should be `FL_thigh_joint`

This is not an Isaac-based asset import and not a USD conversion. It only prepares a normalized URDF copy for a future CPU-only Isaac-based import gate under the documented shutdown cleanup policy.

## P4.3 Use In Isaac-Based Import Smoke

P4.3 reused the normalized URDF at:

```text
/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/normalized/go2_description_normalized.urdf
```

The Isaac-based smoke confirmed `17` mesh references resolved, `12` movable joints were present, USD conversion succeeded, and the asset spawned under CPU-only parent/child isolation. The original URDF remained unmodified.
