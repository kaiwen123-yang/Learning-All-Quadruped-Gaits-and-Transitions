# Isaac Lab PrettyTable Repair

Generated: 2026-05-31

## Scope

P4.1.3 was a narrow dependency gate for the Isaac Lab engineering port. The only directly installed package was:

- `prettytable==3.3.0`

No `packaging` repair, `psutil` repair, broad resolver operation, Isaac Lab reinstall, system CUDA change, driver change, ROS2 change, shell profile edit, RL training, long simulation, or robot control was performed.

## Evidence

The previous empty-scene headless retry failed after `flatdict` and `gymnasium` were repaired because Isaac Lab extension startup imported `prettytable`.

Local Isaac Lab `source/isaaclab/setup.py` confirms:

```text
prettytable==3.3.0
```

Before repair, `prettytable` was missing. `wcwidth` was already installed and importable, so no extra `wcwidth` install was needed in P4.1.3.

## Result

`prettytable==3.3.0` installed successfully inside `allgaits-isaaclab-py311`.

After repair:

- `prettytable` import: passed.
- `wcwidth` import: passed, already present.
- `pip check`: still fails only on the already documented `packaging` and `psutil` resolver conflicts.
- Isaac Lab import: passed.
- Torch CUDA Blackwell smoke: passed.
- Empty scene headless: failed on the next missing dependency, `hid`.

The next dependency was not installed because it was outside the P4.1.3 allowlist.

## Reports

- `$WORKSPACE_ROOT/logs/p4_1_3_dependency_audit_before.log`
- `$WORKSPACE_ROOT/logs/p4_1_3_prettytable_install.log`
- `$WORKSPACE_ROOT/logs/p4_1_3_dependency_audit_after.log`
- `$WORKSPACE_ROOT/reports/p4_1_3_dependency_audit_before.md`
- `$WORKSPACE_ROOT/reports/p4_1_3_prettytable_repair_report.md`
