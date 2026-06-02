# AGENTS

## Project Goal

Reproduce the paper "AllGaits: Learning All Quadruped Gaits and Transitions" in a Windows + WSL2 Ubuntu 22.04 workflow. The first accepted milestone is an educational minimal reproduction of gait timing, CPG rhythm generation, and pattern formation. Strict Isaac Gym reproduction has been attempted and blocked. Isaac Lab migration is now the approved engineering port route, not a strict reproduction.

## Dual-Path Architecture

- `REPO_ROOT=/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions`
- `WORKSPACE_ROOT=/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions`
- `OBSIDIAN_VAULT_DIR=$WORKSPACE_ROOT/notes/obsidian`

`REPO_ROOT` is for Git-controlled code, tests, scripts, configuration templates, and small documentation. `WORKSPACE_ROOT` is for generated outputs, papers, logs, figures, reports, results, checkpoints, videos, temporary files, and the primary Obsidian vault.

All scripts must support overrides through:

- `ALLGAITS_REPO_ROOT`
- `ALLGAITS_WORKSPACE_ROOT`
- `OBSIDIAN_VAULT_DIR`

Any path containing Chinese characters must be handled through variables and quoted in shell scripts.

For Isaac Lab execution, prefer the P4.1.1 ASCII symlink path:

`/home/kaiwen/allgaits_workspace`

It points to the canonical Windows workspace and reduces Unicode path handling risk.

## Output Rules

Do not write run outputs to the current directory by default. Generated figures, logs, results, reports, checkpoints, videos, and temporary files go under `WORKSPACE_ROOT`. Temporary files go under `$WORKSPACE_ROOT/tmp`.

If the Codex sandbox blocks writes to `WORKSPACE_ROOT`, stop and ask the user to add the path as an allowed workspace. Do not use `sudo` to force permissions.

## Obsidian Rules

The primary vault is `OBSIDIAN_VAULT_DIR`. Repository seed notes live under `REPO_ROOT/notes/obsidian` and are synced by `scripts/sync_workspace.sh`. Every note must include YAML frontmatter and use double links for major concepts, including [[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], [[Pattern_Formation]], [[Strict_vs_Port_Strategy]], [[IsaacGym_Legacy_Risk]], and [[IsaacLab_Port_Risk]].

Every encountered error must get an issue note in `05_Issues/` and an entry in `docs/issues_log.md`.

## Git Rules

Work on the active reproduction branch, never directly on `main`. For the P6.4.1 runtime resume the branch is `repro/p6-4-1-runtime-resume-after-wsl-recovery`. Commit types:

- `docs:` documentation, notes, plans
- `chore:` engineering structure and path configuration
- `feat:` functional code
- `test:` tests
- `fix:` repairs

Before stage completion run:

```bash
git status
python3 -m pytest || python scripts/smoke_cpg.py || true
du -ah . | sort -h | tail -50
```

Then run:

```bash
scripts/sync_workspace.sh
```

## Do Not Commit

- `papers/*.pdf`
- `artifacts/`
- `runs/`
- `checkpoints/`
- `videos/`
- `*.pt`, `*.pth`, `*.onnx`
- `*.mp4`, `*.avi`
- `wandb/`
- large archives such as `*.zip`, `*.tar.gz`
- private keys, tokens, passwords, `.env`

## Dependency Rule

Do not install dependencies without explicit user confirmation. First-stage work is read-only environment audit plus minimal math/code reproduction. Do not install Isaac Gym, Isaac Lab, system packages, or CUDA changes in P0/P2.

## P6.4.3 Runtime Rule

P6.4.3 is a `pxr` import-path and RSL-RL config-entrypoint compatibility gate only. Do not install guessed `pxr`, `usd-core`, `openusd`, or `usd-python` packages. Do not hide real `pxr` runtime failures with broad try/except fallbacks or local stubs. Do not run training, PPO update, micro-training, checkpoint creation, videos, GPU reset, or real robot control. P6.5 remains unauthorized until a separate explicit user approval after all prerequisite gates pass.

## P6.4.2 Runtime Rule

P6.4.2 may install only a local-metadata-confirmed Warp dependency inside `allgaits-isaaclab-py311`, after a decision report. The approved repair was `python -m pip install "warp-lang"`, with no `-U`, no `packaging` repair, no `psutil` repair, and no broad dependency repair. If RSL-RL config discovery fails after the Warp fix, do not run trainer-compatible reset/step. P6.5 remains unauthorized.

## P6.4.1 Runtime Rule

P6.4.1 trainer-compatible env work may add static source scaffolding and no-training smoke scripts. Runtime execution must stay CPU-only, parent/child isolated, one env, at most 20 steps, with no optimizer, no PPO update, no checkpoint, no video, and no real robot control. If WSL execution is unavailable, record the blocker and do not claim runtime success. If RSL-RL config discovery fails, do not run the trainer-compatible reset/step smoke unless a later report explicitly justifies independence from that discovery gate.

## P4.3 Runtime Boundary

Go2 Isaac-based import smoke must use CPU-only parent/child process isolation until clean close is fixed. Generated USD, DAE meshes, Go2 archives, Isaac caches, runs, videos, checkpoints, and external IsaacLab content must stay outside Git. P4.3 authorizes no training, no P5/P6 execution, no performance claim, and no real robot control.

## P6.4 Runtime Boundary

P6.4 authorizes only trainer/backend and tiny smoke gates. Official Isaac Lab smoke must stay CPU-only, headless, `num_envs=1`, `max_iterations=1`, no video, no online logging, and no paper claim.

AllGaits-Go2 RL runtime smoke must use parent/child isolation, `SimulationCfg(device="cpu")`, timeout, bounded action `a=[mu, omega] in R^8`, and a maximum joint delta of `0.03 rad`. Micro-training remains skipped unless a future task is trainer-compatible; do not fake a `DirectRLEnv` registration.

No real robot control, GPU reset path, long simulation, performance claim, convergence claim, gait learning claim, COT claim, or paper reproduction claim is allowed.

## Multi-Agent Longtask Rule

For long tasks with explicit subagents:

- Supervisor decomposes work, spawns subagents, and summarizes reports.
- Subagents are read-only by default and must not modify files unless explicitly assigned as workers with a disjoint write scope.
- Only the Integration Worker writes files during integration.
- Final Reviewer performs a read-only pass before commit.
- Any dangerous action must stop and wait for user confirmation.
- Installation and training must not be mixed into documentation or planning tasks.
- Strict Isaac Gym reproduction and Isaac Lab engineering port must remain clearly separated.
- All generated outputs go to `WORKSPACE_ROOT`.
- Docs and Obsidian must be synced before commit.

## Reproduction Boundaries

Strict reproduction means following the paper as closely as possible: Isaac Gym + PhysX + Unitree Go1 + PPO with the AllGaits action interface, gait coupling matrix, pattern formation, rewards, randomization, and evaluation. Engineering port means re-implementing the same behavioral interface in Isaac Lab when legacy Isaac Gym is infeasible; it is not a strict reproduction.

Current stage is P4 Isaac Lab engineering port asset gate. The port can use Go2 URDF assets, but must keep strict reproduction results separate from port results.

## P3.1 Status

The approved strict Isaac Gym import/headless validation reached the import gate and failed:

- `allgaits-igym-py38` was created with Python 3.8.20.
- The local Isaac Gym Preview 4 package hash matched the approved SHA256.
- Isaac Gym was extracted under `WORKSPACE_ROOT/external/isaacgym`.
- `pip install -e` ran only inside `allgaits-igym-py38`.
- `import isaacgym` failed with `libpython3.8.so.1.0` loader error.
- Headless sample, Go1 integration, RL training, and env-count scaling were not run.

Do not bypass this gate without explicit user approval.

## P3.1.1 Status

The final strict Isaac Gym legacy closure gate was run without installs or system changes:

- `libpython3.8.so.1.0` exists in `allgaits-igym-py38`.
- `ldd gym_38.so` showed `libpython3.8.so.1.0 => not found`.
- Command-scoped `LD_LIBRARY_PATH=$CONDA_PREFIX/lib` fixed `import isaacgym`.
- `LD_PRELOAD` was not used.
- Minimal Torch CUDA smoke failed on RTX 5080 capability `[12, 0]` with `no kernel image is available for execution on the device`.
- Official headless sample, Go1 integration, RL training, and env-count scaling were not run.

Strict Isaac Gym route status: `blocked_on_torch_sm120`. Prefer the Isaac Lab engineering port next, clearly labeled as a port.

## P4 Isaac Lab Engineering Port Status

The user approved switching to the Isaac Lab engineering port route. Boundaries:

- allowed: clone official IsaacLab under `WORKSPACE_ROOT/external/IsaacLab`, audit Go2 URDF, create reports/docs/issues, and run headless smoke only after install gates pass;
- forbidden: `sudo`, `apt install`, system CUDA/driver/ROS changes, shell-profile edits, RL training, real robot control, committing external assets or caches, pushing `main`, or describing the port as a strict reproduction.

P4 current state:

- IsaacLab external repo checked out at `v2.3.2` / `37ddf62`.
- Go2 URDF archive SHA256: `690d6863813cd2854c90e0afef3cc8102e3613c91e8f53e4850b85be916852c5`.
- Go2 asset audit passed with 29 links, 28 joints, 12 revolute joints, and 16 fixed joints.
- Go2 config has a real casing mismatch: `Fl_thigh_joint` vs `FL_thigh_joint`.
- AllGaits-to-Go2 mapping is `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.
- Previous Isaac Lab install wording has been corrected: the earlier failure was `blocked_by_wsl_memory_preflight` because installation had not started.
- P4.1 WSL memory is about 23.47 GiB RAM plus 64 GiB swap. This is below the official 32 GB recommendation, but accepted by the user only for install/import/headless smoke.
- `allgaits-isaaclab-py311` was created and Isaac Sim / Isaac Lab packages installed.
- P4.1.1 EULA import gate passed using temporary command-scoped `OMNI_KIT_ACCEPT_EULA=YES`; do not persist this variable to shell profiles.
- Torch Blackwell smoke passed on `torch 2.7.0+cu128`, CUDA `12.8`, capability `[12, 0]`.
- P4.1.2 repaired approved missing dependencies `flatdict==4.0.1` and `gymnasium==1.2.1`.
- P4.1.3 repaired approved missing dependency `prettytable==3.3.0`; `wcwidth` was already present and not installed in that round.
- Empty-scene headless is currently blocked by the next missing dependency: `hid`.

Do not install/reinstall additional dependencies, run Go2 USD conversion, RL training, long simulation, or real robot control until the empty-scene dependency gate is explicitly resolved.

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

## P4.1.5 Agent Boundary Update

For the finite empty-scene gate, stop before Go2 normalization/import if `scripts/test_isaaclab_empty_scene_finite_shutdown.py` fails. The current failure is `finite_empty_scene_timeout` after AppLauncher and SimulationContext-related output.

Do not install dependencies, repair resolver conflicts, run training, run official task stacks, create USD assets, or touch real robot control in response to this failure unless the user explicitly authorizes a new focused gate.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Agent Boundary Update

The progressive empty-scene gate is currently `blocked_at_reset`. Do not continue to one-step/twenty-step, Go2 normalization/import, P5/P6, training, or dependency repair unless the user authorizes a focused follow-up gate.

Only terminate leftover processes whose full command line clearly contains `test_isaaclab_progressive_empty_scene_debug.py` and the current empty-scene debug output path.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
## P4.1.7 Reset Runtime Boundary

For the reset runtime gate, do not install packages, repair dependencies, import Go2, convert USD, create P5/P6 assets, run training, or kill unrelated WSL processes. The only accepted runtime evidence is a bounded Isaac Lab empty-scene variant command with stage markers, heartbeat, partial JSON, and explicit cleanup of exact matching debug-script processes.

Current evidence: `SimulationCfg(device="cpu")` reaches `after_reset`; CUDA/default reset variants hang at `before_reset` with PhysX GPU pipeline fallback warnings. One-step CPU confirmation is pending.

## P4.1.8 CPU Step Confirmation Boundary

CPU one-step and twenty-step empty-scene checks passed under `SimulationCfg(device="cpu")`, but `simulation_app.close()` did not return. Treat CPU step success and shutdown success as separate gates. Do not proceed to Isaac-based Go2 import until a shutdown/cleanup policy is approved or validated. Pure Go2 normalization remains asset-only and must not be mixed with Isaac Sim import or training.

## P4.1.9 Shutdown Policy Boundary

CPU-only Isaac Lab smoke must use parent/child process isolation when clean close is not available. The child must write reset/step JSON before close; the parent may terminate only the child process group it created. Isaac-based Go2 import is allowed only under this policy or after a clean-close fix. Pure Go2 normalization is file-level asset processing and must remain separate from Isaac runtime import.
# 2026-05-31 P5/P6 agent note

For Isaac Lab runtime work, keep using CPU simulation, parent/child process
isolation, explicit timeout, and generated outputs under `WORKSPACE_ROOT`. Do not
commit external assets, USD files, checkpoints, videos, or training runs.

## 2026-05-31 P6.1 note

Normal pytest must keep P6.1 task-registration checks static. Do not call
`gym.make`, parse Isaac Lab env configs, instantiate RL wrappers, start
`AppLauncher`, or run trainer scripts unless a future runtime gate explicitly
approves it.

## 2026-05-31 P6.2 note

Normal pytest may cover the pure FK/IK/action-to-joint-target modules, but it
must not start Isaac. The only approved P6.2 Isaac runtime was the bounded
CPU-only parent/child neutral joint target smoke. Do not run training, official
training stack smoke, micro-training, or real robot control from this branch.

## 2026-05-31 P6.3 note

P6.3 commanded Go2 smokes may use only Isaac Lab joint-position targets under
CPU-only parent/child isolation. Runtime targets must be blended to
`max_delta <= 0.03 rad`, validate joint order and limits, and write JSON before
close. No torque control, training, official training stack smoke,
micro-training, performance claim, convergence claim, paper reproduction claim,
or real robot control is allowed.

## 2026-06-02 P6.4.4/P6.5 Agent Boundary

For RSL-RL config discovery, use AppLauncher bootstrap before importing real
Isaac Lab cfg entry points. Do not replace real cfg entry points with static
metadata to fake trainer compatibility.

P6.5 small controlled training smoke is limited to `num_envs=1`,
`max_iterations=1`, CPU-only, headless, parent/child isolated execution. It may
write ignored run artifacts and forced checkpoints under `runs/training_smoke/`
and `checkpoints/training_smoke/`, but these must not be committed. Do not claim
performance, convergence, gait learning, COT, strict reproduction, paper figure
reproduction, or real robot safety.

## 2026-06-02 P6.6/P7/P8 Agent Boundary

The P6.6/P7/P8 megarun stopped before runtime because WSL command execution was
unavailable. Future agents must not infer that P7 rollout or P8 training ran in
this round.

Before retrying P7/P8, confirm WSL liveness, config discovery, trainer-compatible
reset/step, CPU-only policy, parent/child cleanup, and artifact ignore status.
Keep P8 within `num_envs<=2` and `max_iterations<=10`; do not run paper-scale
training, install packages, repair dependencies, trigger GPU reset, create
committed checkpoints/videos/runs, claim performance/convergence/gait learning/
COT, or touch real robot control.
