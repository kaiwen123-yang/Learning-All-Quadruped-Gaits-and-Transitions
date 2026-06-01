# P6.4 Trainer Backend Gate

Status: `done`.

P6.4 audited Isaac Lab trainer backend dependencies without launching Isaac Sim or training. The gate selected the RSL-RL backend because local Isaac Lab metadata gives the narrowest direct package evidence.

Evidence:

- `$ISAACLAB_ROOT/source/isaaclab_rl/setup.py` declares `rsl-rl-lib==3.1.2` and `onnxscript>=0.5`.
- `$ISAACLAB_ROOT/source/isaaclab_rl/isaaclab_rl.egg-info/requires.txt` repeats the same RSL-RL dependency group.
- `$ISAACLAB_ROOT/scripts/reinforcement_learning/rsl_rl/train.py` checks `rsl-rl-lib` and imports `rsl_rl.runners`.

Installed in `allgaits-isaaclab-py311` only:

- `rsl-rl-lib==3.1.2`
- `onnxscript==0.7.0` satisfying `onnxscript>=0.5`

Intentionally not repaired:

- `rl_games`
- `skrl`
- `packaging`
- `psutil`
- missing broader Isaac Lab dependencies

Final backend state:

- `rsl_rl`: importable.
- `rsl-rl-lib`: installed, version `3.1.2`.
- `rl_games`: missing.
- `skrl`: missing.

`pip check` remains not clean. Known conflicts include `packaging==26.2` versus Isaac package constraints, `psutil==7.2.2` versus `isaacsim-kernel==5.9.8`, `starlette` mismatch, and missing broader Isaac Lab dependencies. P6.4 did not repair those because they were outside the approved narrow trainer backend gate.

Safety boundary: no `sudo`, no `apt`, no `pip install -U`, no `isaaclab.sh -i`, no system CUDA/driver/ROS2 change, and no conda environment recreation.
