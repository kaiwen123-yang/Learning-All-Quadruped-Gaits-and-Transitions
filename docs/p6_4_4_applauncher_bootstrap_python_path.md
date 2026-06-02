# P6.4.4 AppLauncher Bootstrap Python Path

Status: `pxr_available_after_applauncher_only`.

The before/after probe showed:

- direct `isaaclab.sh -p` child before AppLauncher: `ModuleNotFoundError: No module named 'pxr'`.
- after AppLauncher in a headless CPU child: `pxr`, `Usd`, `UsdGeom`,
  `UsdPhysics`, and `PhysxSchema` import successfully.

AppLauncher itself does not simply add a static `pxr` path. The effective
bootstrap happens through SimulationApp/Kit startup and extension loading.
Therefore RSL-RL config discovery must run after AppLauncher when it imports
real Isaac Lab cfg entry points.

The probe used parent/child isolation, wrote JSON before close, did not
instantiate an environment, did not create a runner, did not train, and did not
create a checkpoint.
