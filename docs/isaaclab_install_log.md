# Isaac Lab Install Log

Generated: 2026-05-30

## Status

`install_completed_import_blocked`

The isolated conda environment was created and Isaac Sim / Isaac Lab Python packages were installed inside it only.

## Environment

- Conda env: `allgaits-isaaclab-py311`
- Python: `3.11.15`
- Isaac Lab tag: `v2.3.2`
- Isaac Lab commit: `37ddf626871758333d6ed89cf64ad702aef127d0`
- Isaac Sim pip package target: `isaacsim[all,extscache]==5.1.0`
- Torch target: `torch==2.7.0`, `torchvision==0.22.0`, CUDA `cu128`
- Install command: `./isaaclab.sh --install none`

The `none` learning-framework option was intentional for the first install gate. No RL training framework smoke, env-count scaling, long simulation, or real robot control was started.

## Memory Policy

Official Isaac Lab / Isaac Sim guidance still recommends 32 GB RAM or more. The user accepted the practical 24 GB WSL RAM + 64 GB swap policy only for install/import/headless/asset smoke.

- WSL RAM: about 23.47 GiB.
- Swap: about 64 GiB.
- `memory_below_official_recommended=true`
- `memory_user_accepted_24g_plus_swap=true`
- `training_allowed=false`

## Install Result

Package/source installation completed with process exit code 0. The final VSCode setup helper prompted for the NVIDIA Omniverse EULA and did not accept it in the noninteractive shell:

```text
Do you accept the EULA? (Yes/No): The EULA was not accepted.
```

The next import gate then failed on the same EULA prompt. That is recorded in `docs/isaaclab_import_test.md`.

Logs:

- `$WORKSPACE_ROOT/logs/conda_create_allgaits_isaaclab_py311.log`
- `$WORKSPACE_ROOT/logs/isaaclab_repo_status.log`
- `$WORKSPACE_ROOT/logs/isaaclab_install_24g.log`
- `$WORKSPACE_ROOT/reports/isaaclab_install_24g_report.md`

## External Repo

The official IsaacLab repository was cloned under:

`$WORKSPACE_ROOT/external/IsaacLab`

Checked out tag:

`v2.3.2` at commit `37ddf62`

The external repository is ignored and must not be committed into this project.
