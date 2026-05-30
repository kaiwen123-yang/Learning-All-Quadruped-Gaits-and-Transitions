# Isaac Lab Empty Scene Headless Test

Generated: 2026-05-30

## Status

`skipped_due_to_isaaclab_import_gate`

The official empty scene headless test was not run. Isaac Lab import failed first because Isaac Sim prompted for the NVIDIA Omniverse EULA in a noninteractive shell.

## Intended Command

After the import/EULA gate is resolved and Isaac Lab `v2.3.2` imports in `allgaits-isaaclab-py311`, use:

```bash
cd "$WORKSPACE_ROOT/external/IsaacLab"
./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

Constraints:

- timeout 120 seconds;
- headless only;
- no viewer;
- no RL training;
- no env-count scaling.

## Result Files

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_24g.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_24g_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_24g_result.json`
