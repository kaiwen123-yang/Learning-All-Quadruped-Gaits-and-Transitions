# Path Encoding Guard

Generated: 2026-05-30

## Status

`done`

The canonical Windows-backed workspace contains non-ASCII path components:

```bash
/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
```

P4.1.1 created an ASCII symlink for Isaac Lab execution:

```bash
/home/kaiwen/allgaits_workspace -> /mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions
```

Generated files still physically land in the canonical Windows workspace because the ASCII path is only a symlink.

## Malformed Path Scan

Read-only scan root:

```bash
/mnt/c/Users/ykw/Desktop
```

Patterns checked:

- `U+F03F`
- private-use glyph rendered as missing-glyph question marks
- literal `????`
- `U+FFFD`

Result: no matching malformed folder was found in this round. No folder was deleted automatically.

Reports:

- `$WORKSPACE_ROOT/reports/path_encoding_guard_report.md`
- `$WORKSPACE_ROOT/logs/path_encoding_guard.log`
- `$WORKSPACE_ROOT/reports/malformed_path_scan.md`
- `$WORKSPACE_ROOT/logs/malformed_path_scan.log`

