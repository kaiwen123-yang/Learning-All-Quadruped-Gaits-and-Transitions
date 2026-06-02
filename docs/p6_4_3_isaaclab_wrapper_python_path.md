# P6.4.3 IsaacLab Wrapper Python Path

Status: `wrapper_path_not_sufficient`.

The audit compared `pxr` import visibility across entry points:

- system Python: failed on `ModuleNotFoundError: No module named 'pxr'`.
- direct `allgaits-isaaclab-py311` Python: failed on `ModuleNotFoundError: No module named 'pxr'`.
- `isaaclab.sh -p`: failed on `ModuleNotFoundError: No module named 'pxr'`.

Local `isaaclab.sh` evidence:

- With conda active, `isaaclab.sh -p` selects `${CONDA_PREFIX}/bin/python`.
- The `-p` branch runs the selected Python executable and does not itself launch Isaac Sim.
- Therefore `isaaclab.sh -p` alone is not enough to expose `pxr` in this environment.

Official RSL-RL `train.py` launches `AppLauncher` before importing task/config modules. That suggests a possible future investigation path, but P6.4.3 did not complete a safe bootstrap-based config discovery fix.
