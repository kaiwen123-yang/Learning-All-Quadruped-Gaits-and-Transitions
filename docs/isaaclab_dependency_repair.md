# Isaac Lab Dependency Repair

Generated: 2026-05-31

## Status

`done_for_approved_dependencies`

P4.1.2 repaired the two missing dependencies explicitly approved for this round:

- `flatdict==4.0.1`
- `gymnasium==1.2.1`

Local Isaac Lab `v2.3.2` setup evidence:

```text
29:     "gymnasium==1.2.1",
45:     "flatdict==4.0.1",
```

## Install Path

The first direct install failed while building `flatdict` because `pkg_resources` was missing. The approved fallback was needed:

- `setuptools<82` installed, resulting version `81.0.0`
- `flatdict==4.0.1` installed with `--no-build-isolation`
- `gymnasium==1.2.1` installed

Pip resolver side effects were observed and recorded:

- `packaging` changed to `26.2`
- `cloudpickle==3.1.2` installed as a `gymnasium` dependency
- `farama-notifications==0.0.6` installed as a `gymnasium` dependency

`pip check` did not pass:

```text
isaaclab-rl 0.4.7 has requirement packaging<24, but you have packaging 26.2.
isaacsim-core 5.1.0.0 has requirement packaging==23.0, but you have packaging 26.2.
isaacsim-kernel 5.1.0.0 has requirement psutil==5.9.8, but you have psutil 7.2.2.
```

The repaired modules are importable:

```text
OK flatdict 4.0.1
OK gymnasium 1.2.1
OK pkg_resources
```

## Safety Boundary

No `sudo`, `apt`, system CUDA/driver/ROS2 modification, conda env recreation, shell profile edit, broad Isaac Lab reinstall, training, long simulation, or real robot control was performed.

Reports:

- `$WORKSPACE_ROOT/reports/p4_1_2_dependency_audit_before.md`
- `$WORKSPACE_ROOT/reports/p4_1_2_dependency_repair_report.md`
- `$WORKSPACE_ROOT/logs/p4_1_2_dependency_repair_attempt1.log`
- `$WORKSPACE_ROOT/logs/p4_1_2_setuptools_repair.log`
- `$WORKSPACE_ROOT/logs/p4_1_2_flatdict_no_build_isolation.log`
- `$WORKSPACE_ROOT/logs/p4_1_2_gymnasium_install.log`

