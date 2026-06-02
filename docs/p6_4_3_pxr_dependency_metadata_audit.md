# P6.4.3 PXR Dependency Metadata Audit

Status: `provider_not_metadata_confirmed`.

Local audit searched Isaac Lab source/docs/scripts, Isaac Sim package metadata, AllGaits source, configs, and scripts for `pxr`, `from pxr`, `import pxr`, `usd-core`, `openusd`, `usd-python`, `omni.usd`, and `Pixar`.

Result:

- `pxr` is widely imported by official Isaac Lab modules, including `isaaclab.utils.mesh`.
- Installed Isaac Sim packages include `isaacsim==5.1.0.0`, `isaacsim-core==5.1.0.0`, `isaacsim-rl==5.1.0.0`, and `isaacsim-kernel==5.1.0.0`.
- `pip show pxr usd-core openusd usd-python`: no installed package.
- Local metadata did not authorize installing `pxr`, `usd-core`, `openusd`, or `usd-python`.
- `safe_install_allowed=false`.

No pxr/USD dependency repair was performed in P6.4.3.
