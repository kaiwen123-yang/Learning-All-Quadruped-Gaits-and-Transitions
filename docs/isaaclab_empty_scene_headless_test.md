# Isaac Lab Empty Scene Headless Test

Generated: 2026-05-30

## Status

`skipped_blocked_before_install`

The official empty scene headless test was not run because Isaac Lab / Isaac Sim was not installed. The install gate stopped first due to WSL-visible RAM being below the official Isaac Sim 5.1 minimum.

## Intended Command

After memory is unblocked and Isaac Lab `v2.3.2` is installed in `allgaits-isaaclab-py311`, use:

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

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless.log`: not produced by a real run this round.
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_report.md`: blocker report.
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_result.json`: blocker result.
