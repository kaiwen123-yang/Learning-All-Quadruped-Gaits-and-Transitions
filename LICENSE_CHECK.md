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

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

Run id: `LONGRUN_P4_1_4_TO_P6_SAFE_AUTOPROGRESS_DEPENDENCY_HEADLESS_GO2_PORT_AND_MICRO_TRAINING_SMOKE`

- Branch: `repro/longrun-isaaclab-headless-go2-p5-p6-safe`.
- Strict Isaac Gym remains `blocked_on_torch_sm120`.
- P3.2 strict Go1/legged_gym integration remains `cancelled/no_go`.
- Isaac Lab route remains an engineering port, not strict reproduction.
- Direct approved repair: `hidapi==0.14.0.post2`; `import hid` passed.
- Autogate iteration 1: official empty scene next exposed missing local module `isaaclab`; repaired as local editable `isaaclab==0.54.2` with `--no-deps` only.
- `packaging==26.2` and `psutil==7.2.2` were not modified.
- Isaac Lab import passed after repairs.
- Torch Blackwell smoke passed with `torch==2.7.0+cu128`, `torch.version.cuda==12.8`, CUDA available, capability `[12, 0]`.
- Empty scene headless reached AppLauncher/SimulationContext but did not close inside the bounded window; classified as `empty_scene_headless_timeout_after_startup_needs_manual_review`.
- The leftover empty-scene process was terminated after the outer tool timeout; no `create_empty` process remained.
- Go2 URDF normalization/import were skipped because empty scene did not pass.
- P5 skeleton was skipped because the Isaac Lab + Go2 asset gates did not pass.
- P6.0 official training stack and AllGaits-Go2 micro-training were skipped.
- No performance, convergence, paper reproduction, strict reproduction, or real robot safety claim is allowed.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 License/Asset Boundary Update

No third-party source, Go2 DAE mesh, Go2 ZIP, USD output, Isaac Lab external repository content, Isaac Sim cache, checkpoint, video, or run artifact was added to Git in P4.1.5.

The finite empty-scene gate failed before Go2 normalization/import. The Go2 BSD package metadata and Isaac Lab external license notes remain unchanged.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

## P4.3 Asset Boundary Update

P4.3 generated a Go2 USD conversion artifact under `WORKSPACE_ROOT/external/assets/go2_urdf/usd/`. This artifact, the original Go2 archive, DAE meshes, Isaac caches, and external IsaacLab checkout remain outside Git.
# 2026-05-31 P5/P6 license/storage note

No new third-party source, external asset, USD, DAE mesh, checkpoint, video, or
training artifact is intended to be committed by the P5/P6 adapter skeleton.
Generated reports remain under the workspace output tree.

## P6.4.3 PXR Metadata Boundary

P6.4.3 did not install `pxr`, `usd-core`, `openusd`, `usd-python`, or any other guessed USD provider. Local Isaac Lab/Isaac Sim metadata did not confirm a standalone pxr package/constraint. No third-party source, external asset, USD/DAE mesh, Isaac Sim cache, checkpoint, video, run artifact, token, or key is intended to be committed by this gate.

## P6.4.1 Trainer-Compatible Env Boundary

P6.4.1 added only project-owned source scaffolding, tests, scripts, and docs for a trainer-compatible DirectRLEnv smoke gate. It did not vendor Isaac Lab, Go2 assets, USD/DAE meshes, checkpoints, videos, runs, external archives, or third-party source into Git. No dependency install was performed in this round.

## 2026-05-31 P6.1 note

P6.1 adds only project-local Python metadata/tests/docs. It does not vendor
trainer backends, external Isaac Lab sources, assets, checkpoints, videos, or
training outputs.

## 2026-05-31 P6.2 note

P6.2 adds project-local FK/IK/command-path code, tests, scripts, and docs. It
does not vendor Go2 meshes, USD files, Isaac Lab source, trainer backends,
checkpoints, videos, or run artifacts.

## 2026-05-31 P6.3 note

P6.3 adds only project-local planner/runtime-smoke scripts, tests, docs, and
Obsidian notes. It does not vendor external Isaac Lab source, Go2 assets,
USD/DAE files, checkpoints, videos, or trainer backend packages.

## 2026-06-01 P6.4 note

P6.4 installed `rsl-rl-lib==3.1.2` and `onnxscript>=0.5` only inside the existing `allgaits-isaaclab-py311` conda environment, based on local Isaac Lab metadata. No third-party source code, Go2 assets, USD/DAE files, Isaac Lab external repository content, checkpoints, videos, run artifacts, or trainer outputs are intended to be committed.

Official Cartpole smoke outputs remain under ignored Isaac Lab/workspace paths. AllGaits-Go2 micro-training was skipped, so no AllGaits checkpoint was produced.

## P6.4.2 Warp Dependency Note

P6.4.2 installed `warp-lang==1.14.0` inside the local `allgaits-isaaclab-py311` conda environment after local Isaac Lab metadata confirmed `warp-lang` as a required dependency. No vendored wheel, package cache, or external dependency artifact is committed to this repository. Review the package license from the installed environment or upstream package metadata before any redistribution decision.

## P6.4.4/P6.5 Storage And Dependency Note

P6.4.4 did not install `pxr`, `usd-core`, `openusd`, `usd-python`, or any other
guessed USD provider. It used the already installed Isaac Sim extension-cache
provider under `isaacsim/extscache`.

P6.5 produced ignored run output and a forced `model_0.pt` checkpoint under
workspace training-smoke directories. These artifacts are not intended to be
committed or redistributed. No external Isaac Lab source, Go2 USD/DAE assets,
Isaac Sim cache, video, token, key, or PDF is intended to be committed by this
gate.

## P6.6/P7/P8 Storage And Dependency Note

The P6.6/P7/P8 megarun was blocked before runtime by WSL command execution
unavailability. No package install, dependency repair, third-party source,
external asset, USD/DAE file, Isaac Sim cache, checkpoint, video, run artifact,
token, key, or PDF was added for this round.

The only P6.5 checkpoint remains in ignored workspace storage and must not be
committed or redistributed.
