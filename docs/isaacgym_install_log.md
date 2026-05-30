# Isaac Gym Install Log

Generated: 2026-05-30T19:50:00+08:00

## Scope

This records P3.1 strict Isaac Gym import/headless validation. The approved scope was limited to:

- create conda environment `allgaits-igym-py38` with Python 3.8;
- extract the local Isaac Gym Preview 4 package to `WORKSPACE_ROOT/external/isaacgym`;
- install the Isaac Gym Python package only inside `allgaits-igym-py38`;
- run `import isaacgym`;
- run one official headless sample only if import succeeds.

No `sudo`, `apt`, system CUDA changes, Isaac Lab install, RL training, large env training, main push, or merge was performed.

## Package Evidence

- Local package: `$WORKSPACE_ROOT/external/downloads/IsaacGym_Preview_4_Package.tar.gz`
- Size: 201,141,673 bytes
- SHA256: `c51d77ac1144b91b356f439c7313d8d59468147e37187ebffe7cdbc3154fdb8f`
- Hash status: matched the expected user-provided value.
- Extracted Python package: `$WORKSPACE_ROOT/external/isaacgym/isaacgym/python`

## Conda Evidence

- Conda was not on PATH in a non-interactive shell.
- The session temporarily sourced `/home/kaiwen/miniconda3/etc/profile.d/conda.sh`.
- Conda version after sourcing: `conda 26.1.1`.
- Environment: `allgaits-igym-py38`
- Python: `Python 3.8.20`

## Installation Result

`conda run -n allgaits-igym-py38 python -m pip install -e "$ISAACGYM_PY_DIR"` completed successfully.

Installed key packages:

- `isaacgym 1.0rc4` editable from `$WORKSPACE_ROOT/external/isaacgym/isaacgym/python`
- `torch 2.4.1+cu121`
- `torchvision 0.19.1`
- CUDA wheel packages from the PyTorch dependency set inside the conda environment only.

## Logs

- `$WORKSPACE_ROOT/logs/conda_gate.log`
- `$WORKSPACE_ROOT/logs/conda_create_allgaits_igym_py38.log`
- `$WORKSPACE_ROOT/logs/isaacgym_extract.log`
- `$WORKSPACE_ROOT/logs/isaacgym_pip_install.log`

