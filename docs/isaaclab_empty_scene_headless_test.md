# Isaac Lab Empty Scene Headless Test

Generated: 2026-05-30

## Status

`failed`

Failure type:

`empty_scene_headless_missing_python_dependency`

The official v2.3.2 script path is:

```bash
scripts/tutorials/00_sim/create_empty.py
```

The previously suggested `source/standalone/tutorials/00_sim/create_empty.py` path does not exist in this checkout.

## Attempted Command

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
OMNI_KIT_ACCEPT_EULA=YES \
ALLGAITS_WORKSPACE_ROOT=/home/kaiwen/allgaits_workspace \
ISAACLAB_ROOT=/home/kaiwen/allgaits_workspace/external/IsaacLab \
PYTHONPATH=/home/kaiwen/allgaits_workspace/external/IsaacLab/source/isaaclab:... \
timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless
```

The first wrapper attempt failed before launch because `isaaclab` was not discoverable. A second attempt added the Isaac Lab `source/*` directories through command-scoped `PYTHONPATH`; Isaac Sim then launched far enough to create a Kit log, but the script failed on missing Python dependencies.

Observed missing modules:

- `flatdict`
- `gymnasium`

No `sudo`, `apt`, reinstall, shell profile edit, RL training, long simulation, viewer, or real robot control was attempted.

Reports:

- `$WORKSPACE_ROOT/logs/isaaclab_empty_scene_headless_eula_retry.log`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_eula_retry_report.md`
- `$WORKSPACE_ROOT/reports/isaaclab_empty_scene_headless_eula_retry_result.json`

## Next Gate

Stop and repair the Isaac Lab Python dependency gate only after explicit user approval for the required install action. Go2 normalization and import/USD smoke remain skipped.
