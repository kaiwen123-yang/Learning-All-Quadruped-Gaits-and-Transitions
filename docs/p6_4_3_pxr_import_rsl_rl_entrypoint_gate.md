# P6.4.3 PXR Import RSL-RL Entrypoint Gate

Status: `blocked`.

P6.4.3 investigated the P6.4.2 blocker `ModuleNotFoundError: No module named 'pxr'` during RSL-RL config discovery for `AllGaits-Go2-RL-Smoke-v0`.

Findings:

- Missing `pxr` was reproduced.
- System Python could not import `pxr.Usd` / `pxr.UsdGeom`.
- Direct `allgaits-isaaclab-py311` Python could not import `pxr.Usd` / `pxr.UsdGeom`.
- `isaaclab.sh -p` could not import `pxr.Usd` / `pxr.UsdGeom`; it used the same conda Python path and did not add a direct pxr provider.
- `AppLauncher` order in official `train.py` confirms official scripts launch Isaac Sim before task/config imports, but the P6.4.3 bootstrap probe did not produce a successful pxr sentinel.
- Local metadata did not confirm a safe standalone `pxr`, `usd-core`, `openusd`, or `usd-python` provider.
- Lazy-importing AllGaits real cfg entry points was rejected because it would fake trainer compatibility.

No dependency install was performed. No training, PPO update, micro-training, checkpoint, video, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, strict reproduction claim, real robot safety claim, or real robot control occurred.

Next gate: local Isaac Sim pxr provider or AppLauncher bootstrap path investigation.
