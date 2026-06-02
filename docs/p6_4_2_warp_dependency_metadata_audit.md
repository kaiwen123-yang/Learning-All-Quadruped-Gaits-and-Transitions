# P6.4.2 Warp Dependency Metadata Audit

Status: `confirmed_dependency_installed`.

The local metadata audit confirmed that the Python module `warp` should be provided by NVIDIA Warp through the `warp-lang` package.

Evidence:

- `/home/kaiwen/allgaits_workspace/external/IsaacLab/source/isaaclab/setup.py`: includes `"warp-lang"` in `INSTALL_REQUIRES`.
- `/home/kaiwen/allgaits_workspace/external/IsaacLab/source/isaaclab/isaaclab.egg-info/requires.txt`: includes `warp-lang`.
- `/home/kaiwen/allgaits_workspace/external/IsaacLab/source/isaaclab/isaaclab.egg-info/PKG-INFO`: includes `Requires-Dist: warp-lang`.
- `/home/kaiwen/allgaits_workspace/external/IsaacLab/docs/requirements.txt`: includes `warp-lang`.
- Isaac Lab source imports `warp as wp` in `isaaclab/utils/array.py` and multiple asset/sensor/utils modules.

Decision:

- safe_install_allowed: `true`
- install command: `python -m pip install "warp-lang"`
- environment: `allgaits-isaaclab-py311`
- no broad repair, no `pip install -U`, no `packaging` repair, no `psutil` repair.

Result:

- Installed `warp-lang==1.14.0`.
- `import warp` passed.
- `pip check` remains not clean, but the `warp-lang` missing dependency is resolved.
- Known unresolved conflicts remain: `packaging==26.2`, `psutil==7.2.2`, `starlette`, and broader missing Isaac Lab dependencies.

Workspace evidence:

- `reports/p6_4_2/warp_import_dependency_audit.json`
- `reports/p6_4_2/warp_import_dependency_audit.md`
- `reports/p6_4_2/warp_dependency_install_decision.md`
- `logs/p6_4_2/warp_dependency_install.log`
- `logs/p6_4_2/pip_check_after_warp_fix.log`
