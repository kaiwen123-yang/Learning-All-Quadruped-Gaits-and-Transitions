# Isaac Lab Empty Scene Headless Test

Generated: 2026-05-31

## Status

`failed_missing_next_dependency`

Failure type:

`empty_scene_headless_missing_next_dependency`

## P4.1.3 Update

P4.1.3 installed only the approved local Isaac Lab dependency `prettytable==3.3.0`. `wcwidth` was already present as `0.7.0` and was not installed in this round.

The import gate and Torch Blackwell smoke still passed after this repair. The official empty-scene headless command then failed on the next missing Python module:

```text
ModuleNotFoundError: No module named 'hid'
```

`hid` was not installed because it was outside the P4.1.3 allowlist. Go2 URDF normalization and import/USD smoke remain skipped until empty-scene headless passes.

P4.1.3 reports:

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_after_prettytable_repair.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_prettytable_repair_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_prettytable_repair_result.json`

## P4.1.2 Result

P4.1.2 repaired the previously observed `flatdict` and `gymnasium` blockers, then retried the official local command:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

The wrapper used the current conda env `PATH`, temporary `OMNI_KIT_ACCEPT_EULA=YES`, ASCII workspace path, and command-scoped Isaac Lab `source/*` `PYTHONPATH`.

## Result

Isaac Sim launched and Isaac Lab reached `SimulationContext`, but extension startup logged the next missing Python module:

```text
ModuleNotFoundError: No module named 'prettytable'
```

Local Isaac Lab `source/isaaclab/setup.py` lists:

```text
24:     "prettytable==3.3.0",
```

`prettytable` was not installed because it was outside this round's approved allowlist. The tutorial script is an infinite simulation loop; after timeout handling failed to clean the child process, the residual `create_empty.py --headless` process was killed manually to enforce the no-long-simulation boundary.

No viewer, RL training, Go2 import, USD conversion, or real robot control was started.

Reports:

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_after_dependency_repair.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_dependency_repair_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_after_dependency_repair_result.json`
