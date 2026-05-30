# License Check

## Local Repository

No project license has been selected yet. Until the user chooses a license, treat this repository as private/internal reproduction scaffolding and avoid redistribution claims.

## Paper

The OpenReview page for "AllGaits: Learning All Quadruped Gaits and Transitions" lists CC BY 4.0 metadata for the paper entry: <https://openreview.net/forum?id=i3hPyjG4lC>.

## Third-Party Code Policy

No third-party source code was copied in P0/P2. The minimal CPG implementation was written from the equations in the paper.

## Surveyed Repositories

- AllGaits official code: not found in the initial survey.
- CPG-RL: paper found; no confirmed official code repository found in the initial survey.
- DeepTransition: GitHub search result reports MIT license; use only as a read-only reference unless reviewed again.
- legged_gym: repository has a visible license file and legacy Isaac Gym dependency targets.
- IsaacGymEnvs: repository has a visible license file, but is archived/read-only as of 2026-04-14.
- Isaac Lab: GitHub page lists BSD-3-Clause and Apache-2.0 license metadata.
- Unitree RL Gym: repository page states BSD 3-Clause license.
- Unitree RL Lab: repository page states Apache-2.0 license.
- walk-these-ways: repository page states MIT, but it carries additional `legged_gym`/`rsl_rl` license considerations and includes run/checkpoint-like content.

## Next License Actions

1. Choose this repository's own license before public release.
2. If later importing upstream code, record exact commit, license file, and whether the import is submodule, vendored copy, or conceptual reference.
3. Do not move code with unclear license into this repository.
4. NVIDIA Isaac Gym and Isaac Sim packages are subject to NVIDIA terms and must be user-provided/approved before handling.
5. The user-provided Go2 URDF package declares `BSD` in `GO2_URDF/package.xml`; the archive and mesh files remain outside Git under `WORKSPACE_ROOT/external/assets/go2_urdf`.
6. The official IsaacLab repository was cloned only under `WORKSPACE_ROOT/external/IsaacLab` and is not vendored into this repository.
7. Isaac Sim / Omniverse packages prompt for the NVIDIA Omniverse EULA during import. Do not bypass or accept this automatically; acceptance must be an explicit user action or follow an official documented noninteractive mechanism.
8. P4.1.2 installed only the approved local Isaac Lab dependency repair targets directly: `flatdict==4.0.1` and `gymnasium==1.2.1`, with approved `setuptools<82` / `wheel` fallback for `flatdict`; pip dependency side effects are documented in `docs/isaaclab_dependency_repair.md`.
9. P4.1.3 installed only the approved local Isaac Lab dependency repair target directly: `prettytable==3.3.0`; `wcwidth` was already present and was not installed in this round. `packaging` and `psutil` conflicts remain documented and unrepaired.
