# Isaac Lab Resolver Conflicts

Generated: 2026-05-31

## Status

`documented_not_repaired`

P4.1.3 intentionally did not repair resolver conflicts. The round installed only `prettytable==3.3.0` in the existing `allgaits-isaaclab-py311` environment.

## Current `pip check`

```text
isaaclab-rl 0.4.7 has requirement packaging<24, but you have packaging 26.2.
isaacsim-core 5.1.0.0 has requirement packaging==23.0, but you have packaging 26.2.
isaacsim-kernel 5.1.0.0 has requirement psutil==5.9.8, but you have psutil 7.2.2.
```

## Decision

- `packaging` conflict: documented and unrepaired.
- `psutil` conflict: documented and unrepaired.
- No broad pip resolver repair was run.
- No `pip install -U` was run.
- No additional package was installed for these conflicts.

If an Isaac Lab runtime failure is explicitly caused by `packaging` or `psutil`, handle it in a separate narrow resolver gate after user approval.

## Related Reports

- `$WORKSPACE_ROOT/reports/p4_1_3_dependency_audit_before.md`
- `$WORKSPACE_ROOT/reports/p4_1_3_prettytable_repair_report.md`
- `$WORKSPACE_ROOT/logs/p4_1_3_dependency_audit_after.log`

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

Known resolver conflicts remain documented and unrepaired:

- `isaaclab-rl 0.4.7` requires `packaging<24`; installed `packaging==26.2`.
- `isaacsim-core 5.1.0.0` requires `packaging==23.0`; installed `packaging==26.2`.
- `isaacsim-kernel 5.1.0.0` requires `psutil==5.9.8`; installed `psutil==7.2.2`.
- After local `isaaclab==0.54.2 --no-deps`, pip check also lists missing optional/core declared dependencies. These were not installed because empty-scene runtime did not directly fail on them yet.

Policy: do not modify `packaging` or `psutil` unless runtime explicitly fails because of them and a resolver decision report identifies a single safe version.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
