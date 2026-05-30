# Need User Input

## Paper PDF Source

User provided PDF:

`/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/2411.04787v1.pdf`

Archived project source:

`/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/papers/2411.04787v1.pdf`

Status: copied with non-overwriting archive logic. The PDF must not be committed to GitHub. Only hash, size, page-count estimate, source path, and verification logs are tracked.

SHA256:

`3dffecb5fcdf572b86c517c1729201142a6c29ec343eecef5fc3a08fec9ae13e`

## P3.1 User Approval Status

The user approved:

1. Creating conda environment `allgaits-igym-py38`.
2. Using the local Isaac Gym Preview 4 package.
3. Extracting it to `$WORKSPACE_ROOT/external/isaacgym`.
4. Installing the Isaac Gym Python package in `allgaits-igym-py38`.
5. Running `import isaacgym`.
6. Running one official headless sample only if import succeeded.

P3.1 result: `import isaacgym` failed, so the headless sample was not run.

## Still Needed After P3.1

1. Decide whether to approve a strict-route retry using only a temporary per-command loader path for the existing conda environment.
2. Decide whether the observed RTX 5080 / `sm_120` warning is enough to stop strict Isaac Gym and move to the Isaac Lab engineering port.
3. Explicit approval is still required before any Isaac Lab install, Go1 integration, RL training, or environment-count simulation.

## P4 Isaac Lab Port Gate

The user approved switching from strict Isaac Gym to the Isaac Lab engineering port. The strict route is closed as `blocked_on_torch_sm120`.

The previous memory blocker is corrected and resolved only for install/import/headless under the user-approved 24G policy:

- Previous failure type: `blocked_by_wsl_memory_preflight`.
- Resolution: `resolved_for_install_import_headless_under_user_24g_policy`.
- Current WSL memory: about 23.47 GiB RAM plus 64 GiB swap.
- Official recommendation remains 32 GB RAM or more.
- Training remains blocked.

P4.1 created `allgaits-isaaclab-py311` and installed Isaac Sim / Isaac Lab packages. P4.1.1 recorded the user's explicit NVIDIA Omniverse / Isaac Sim EULA acceptance and used temporary command-scoped `OMNI_KIT_ACCEPT_EULA=YES`; the import gate passed and Torch Blackwell smoke passed.

P4.1.2 repaired the approved missing Python dependencies:

- `flatdict==4.0.1`
- `gymnasium==1.2.1`

Current blocker: empty-scene headless now exposes the next missing local Isaac Lab dependency:

- `prettytable==3.3.0`

This version is listed in local `IsaacLab/source/isaaclab/setup.py`, but it was not in the P4.1.2 approved allowlist and was not installed.

User input needed: approve another narrow dependency gate for `prettytable==3.3.0`, and decide whether to repair the `packaging` resolver conflict caused by the approved `setuptools<82 wheel` fallback. Until the empty-scene gate passes, do not run Go2 USD conversion, RL training, long simulation, or real robot control.
