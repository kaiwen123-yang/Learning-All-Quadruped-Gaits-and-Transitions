# P6.4.4 Local Isaac Sim PXR Provider

Status: `provider_found_metadata_confirmed`.

`pxr` is present on disk under the Isaac Sim extension cache:

`/home/kaiwen/miniconda3/envs/allgaits-isaaclab-py311/lib/python3.11/site-packages/isaacsim/extscache/omni.usd.libs-1.0.1+69cbf6ad.lx64.r.cp311`

The PhysX schema extension needed by Isaac Lab is also present:

`/home/kaiwen/miniconda3/envs/allgaits-isaaclab-py311/lib/python3.11/site-packages/isaacsim/extscache/omni.usd.schema.physx-107.3.26+107.3.3.lx64.r.cp311.u353`

Evidence:

- `pxr/Usd/__init__.py`, `pxr/Usd/_usd.so`, `pxr/UsdGeom/__init__.py`, and
  `pxr/UsdGeom/_usdGeom.so` exist.
- USD native libraries such as `libusd_tf.so`, `libusd_usd.so`, and
  `libusd_usdGeom.so` exist.
- `isaacsim-extscache-kit==5.1.0.0` metadata is present and `isaacsim` metadata
  lists this cache package under the `extscache` extra.
- `omni.usd.libs/config/extension.toml` identifies `Omni USD Libraries` and
  includes `[[python.module]] path = "."`.

Default conda Python still cannot import `pxr`; scoped `PYTHONPATH` plus
`LD_LIBRARY_PATH` can import `Usd`, `UsdGeom`, `UsdPhysics`, and `PhysxSchema`.
The chosen fix path is AppLauncher bootstrap rather than shell profile edits or
guessed dependency installation.
