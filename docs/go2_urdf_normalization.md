# Go2 URDF Normalization

Generated: 2026-05-30

## Status

`skipped_due_to_empty_scene_not_passed`

The normalization script exists, but P4.1 did not run normalization because the required earlier gates did not pass:

1. Isaac Lab import failed on the NVIDIA Omniverse EULA prompt.
2. Empty scene headless was skipped.
3. Go2 normalization is only allowed after empty scene headless succeeds.

## Planned Normalization

The original URDF archive and unpacked source must not be modified. The script generates a copy at:

`$WORKSPACE_ROOT/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`

Normalization goals:

- Rewrite `package://go2_description/dae/...` mesh references to local generated-copy paths.
- Copy the DAE meshes used by the URDF into the normalized asset directory.
- Preserve URDF joint names.
- Preserve AllGaits-to-Go2 mapping: `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Record the known config issue: `Fl_thigh_joint` should be `FL_thigh_joint`.

## Script

```bash
python3 scripts/test_go2_urdf_normalization.py
```

The script uses only Python stdlib and does not require Isaac Lab for normal pytest collection.

## Reports

- `$WORKSPACE_ROOT/reports/go2_urdf_normalization_24g_report.md`
- `$WORKSPACE_ROOT/logs/go2_urdf_normalization_24g.log`

