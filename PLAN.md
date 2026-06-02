# PLAN

## P6.4 Trainer Backend And Small RL Smoke

- P6.4 trainer backend gate: `done_rsl_rl_available`.
- P6.4 official training stack smoke: `passed_cartpole_direct_cpu_1env_1iter`.
- P6.4 AllGaits-Go2 RL env reset/step smoke: `done`.
- P6.4 AllGaits-Go2 micro-training smoke: `skipped_task_registration_unclear`.
- P6.4.1 trainer-compatible env integration: `partial_runtime_blocked_by_entrypoint_import`.
- P6.4.1 RSL-RL config discovery: `failed_missing_pxr`.
- P6.4.1 trainer-compatible env reset/step: `skipped_rsl_rl_config_discovery_failed`.
- P6.4.2 warp import / RSL-RL config compatibility: `partial_warp_fixed_next_blocker_missing_pxr`.
- P6.4.3 pxr import / RSL-RL entrypoint compatibility: `blocked_provider_not_metadata_confirmed`.
- P6.4.3 pxr fix path: `blocked`.
- P6.5 readiness: `not_ready`.
- P6.5 small controlled training: `not_started`, requires separate explicit approval.
- P6.paper-scale training: `forbidden_current_hardware_policy`.
- Performance claims: `forbidden_until_real_training_and_evaluation`.
- Real robot deployment: `forbidden_until_separate_safety_plan_and_user_approval`.

P6.4.3 reproduced the missing `pxr` blocker under system Python, direct conda Python, and `isaaclab.sh -p`. Local metadata did not confirm a safe standalone `pxr`, `usd-core`, `openusd`, or `usd-python` provider, and lazy-importing the real cfg entry points would fake trainer compatibility. This does not prove training. This does not prove locomotion. This does not prove gait learning. This does not reproduce paper results. P6.5 still requires separate approval.

## P4.3 Isaac-Based Go2 Import/USD Smoke CPU-Only Parent/Child Gate

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.9 shutdown cleanup policy: `process_isolated_controlled_termination_required`
- P4.2 pure Go2 URDF normalization: `done`
- P4.3 Isaac-based Go2 import/USD smoke: `done`
- P4.3 Go2 USD conversion: `done`
- P4.3 Go2 asset spawn: `done`
- P4.3 Go2 CPU one-step smoke: `done`
- P5: `ready_for_pure_adapter_skeleton`
- P6: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`
- GPU reset: `unresolved_blocked_at_reset_after_physx_gpu_pipeline_warnings`
- Go2 asset gate: `passed_cpu_parent_child_one_step`

## P0 Repository Initialization And Environment Audit

- Goal: establish dual-path layout, Git branch, environment audit, and safety rules.
- Input: WSL2 Ubuntu 22.04.5, existing empty GitHub repo, local paper PDF, current CUDA/conda state.
- Output: repository skeleton, `docs/environment_audit.md`, workspace directories, Obsidian framework.
- Acceptance: audit commands recorded, no installs, no training, no system CUDA changes, branch `repro/bootstrap` active.
- Current status: done.
- Risks: WSL-visible memory is about 15 GiB; legacy Isaac Gym may not support Ubuntu 22.04/RTX 5080 cleanly.
- Next step: keep audit artifacts synced to `WORKSPACE_ROOT`.

## P1 Paper Decomposition And Obsidian Knowledge Network

- Goal: decompose AllGaits into architecture, equations, MDP, training, evaluation, and risks.
- Input: `2411.04787v1.pdf`, arXiv/OpenReview text, user-provided reproduction constraints.
- Output: Obsidian notes under `01_Paper/`, `02_Method/`, and `04_Reproduction_Log/`.
- Acceptance: facts cite paper page/section where available; unclear figures are marked for manual review.
- Current status: done.
- Risks: local PDF extraction libraries are not installed in the audit Python; use OpenReview PDF text and local file existence for now.
- Next step: manually review paper figures before strict reproduction.

## P2 Educational Minimal CPG Reproduction

- Goal: reproduce the math layer without Isaac Gym or RL training.
- Input: CPG equations, gait timing templates, pattern formation equations.
- Output: `src/allgaits/paths.py`, `gaits.py`, `cpg.py`, `pattern_formation.py`, plots, JSON matrices, tests.
- Acceptance: `python3 -m pytest` passes; `scripts/smoke_cpg.py` writes all outputs to `WORKSPACE_ROOT`.
- Current status: done.
- Risks: Fig. 3 contact timing values still need direct local PDF visual verification after the PDF is placed under `WORKSPACE_ROOT/papers`.
- Next step: run smoke scripts and tests.

## P1.1 Figure 3 Timing And Phase Convention Audit

- Goal: audit Fig. 3 contact timing, leg order, phase matrix convention, and CPG coupling sign.
- Input: user-provided Fig. 3 values, `gaits.py`, `cpg.py`, exported JSON.
- Output: `docs/figure3_timing_audit.md`, `docs/leg_order_and_phase_convention.md`, audit script and tests.
- Acceptance: Fig. 3 wording fixed, Amble corrected, `python3 -m pytest` passes.
- Current status: done.
- Risks: local PDF visual verification still depends on PDF source alignment.
- Next step: use archived local PDF for traceability.

## P1.2 Local PDF Alignment And Traceability

- Goal: archive local PDF, compute hash, verify paper anchors, and build claim traceability.
- Input: `$WORKSPACE_ROOT/2411.04787v1.pdf`.
- Output: `docs/paper_pdf_source_alignment.md`, `docs/paper_claim_traceability.md`, workspace reports.
- Acceptance: PDF copied to `$WORKSPACE_ROOT/papers`, not committed, hash recorded, traceability table written.
- Current status: done in `LONGTASK_PDF_TRACEABILITY_AND_ISAACGYM_FEASIBILITY_WITH_SUBAGENTS`.
- Risks: local PDF parser is lightweight; manual visual review remains useful.
- Next step: user approval gate for P3.1.

## P2 Source Survey Update

- Goal: survey AllGaits, CPG-RL, DeepTransition, legged_gym, IsaacGymEnvs, Isaac Lab, Unitree references.
- Input: upstream README/web pages.
- Output: `docs/source_code_survey.md`, `LICENSE_CHECK.md`.
- Acceptance: no clone, no vendoring, license risks recorded.
- Current status: done/updated in longtask.
- Risks: upstream requirements may be stale.
- Next step: choose source strategy only after feasibility gate.

## P3 Isaac Gym Strict Reproduction Feasibility

- Goal: validate whether the paper stack can run in this hardware/software environment.
- Input: Python 3.8 conda environment, Isaac Gym Preview 4, Unitree Go1 assets, PPO code.
- Output: import test, headless sample test, 128/256/512 environment smoke test plan.
- Acceptance: Isaac Gym imports, headless sample runs, small env count runs without memory or driver failures.
- Current status: plan done in longtask.
- Risks: NVIDIA marks Isaac Gym legacy; Ubuntu 22.04 and RTX 5080 are outside the safest documented target.
- Next step: P3.1 waiting for user approval before any install/import/headless validation.

## P3.1 Isaac Gym Installation Import Headless Validation

- Goal: create isolated environment and validate Isaac Gym import/headless only after approval.
- Input: user confirmation checklist and Isaac Gym Preview 4 package path.
- Output: import logs, headless logs, issue notes.
- Acceptance: no training, no Go1 integration until import/headless pass.
- Current status: blocked at `import_failed`.
- Results: conda environment creation, package hash check, extraction, and `pip install -e` succeeded; `import isaacgym` failed with `libpython3.8.so.1.0` loader error; headless sample was skipped.
- Risks: RTX 5080/WSL2 compatibility remains unvalidated; PyTorch warned that `sm_120` is not supported by the installed CUDA wheel.
- Next step: either explicitly approve a narrow strict-route import retry, or move to the Isaac Lab engineering port longtask.

## P3.1.1 Strict Isaac Gym Libpython Closure Gate

- Goal: close the P3.1 libpython import blocker and test the minimum CUDA viability of the strict Isaac Gym Python environment.
- Input: existing `allgaits-igym-py38` env and extracted Isaac Gym Preview 4 package.
- Output: loader-path import test, Torch `sm_120` smoke test, final strict-route decision.
- Acceptance: no installs, no system changes, no training, no headless sample unless import and CUDA smoke both pass.
- Current status: blocked_on_torch_sm120.
- Results: command-scoped `LD_LIBRARY_PATH` fixed `import isaacgym`, but minimal Torch CUDA tensor execution failed with `no kernel image is available for execution on the device`.
- Next step: move to Isaac Lab engineering port longtask unless the user explicitly approves a new environment-level CUDA/PyTorch strategy.

## P3.2 Go1/legged_gym Strict Integration

- Goal: integrate Go1/legged_gym only if the strict Isaac Gym import/headless/CUDA gates pass.
- Current status: cancelled/no_go.
- Reason: P3.1.1 final status is `blocked_on_torch_sm120`; strict Isaac Gym cannot execute the minimal CUDA smoke on RTX 5080 under the current approved stack.
- Next step: do not enter strict Go1/legged_gym integration unless the user explicitly approves a new strict-route environment strategy.

## P4 Isaac Lab Engineering Port

- Goal: create a fallback implementation in Isaac Lab if strict Isaac Gym fails.
- Input: Isaac Lab `v2.3.2`, Isaac Sim 5.x, Python 3.11, user-provided Go2 URDF, AllGaits CPG interface.
- Output: engineering port plan, Go2 asset audit, leg-order mapping, install/headless/import gates.
- Acceptance: explicitly documented as a port, not a strict reproduction.
- Current status: in_progress.
- Results: strict Isaac Gym route marked `blocked_on_torch_sm120`; Isaac Lab port route documented as engineering port; Go2 zip archived and unpacked; Go2 URDF stdlib asset audit passed; leg mapping passed; P4.1.1 EULA import and Torch CUDA smoke passed; P4.1.2 repaired `flatdict` and `gymnasium`; P4.1.3 repaired `prettytable`.
- Risks: results may not match the paper because simulator, APIs, and assets differ; current WSL memory is below the official Isaac Lab / Isaac Sim 32 GB recommendation; empty-scene headless currently exposes the next missing Isaac Lab Python dependency, `hid`.
- Next step: run another narrow dependency gate only after user approval and after confirming the exact `hid` package requirement from local Isaac Lab metadata or official docs.

## P4.0 WSL Memory Repair

- Goal: recheck WSL memory after user `.wslconfig` update.
- Current status: done_under_user_24g_policy.
- Results: previous WSL RAM was about 15 GiB; current WSL RAM is about 23.47 GiB with 64 GiB swap.
- Policy: still below official 32 GB recommendation, accepted only for install/import/headless/asset smoke.
- Training status: blocked_until_user_explicit_approval_and_resource_review.

## P4.1 Isaac Lab Install Import Headless

- Goal: create `allgaits-isaaclab-py311`, install Isaac Lab/Isaac Sim only inside that env, run import, torch CUDA, and empty scene headless gates.
- Current status: partial_gate.
- Reason: installation completed; the initial import was blocked by EULA, then P4.1.1 resolved the EULA import gate and Torch CUDA gate; P4.1.2 repaired approved `flatdict` / `gymnasium`; P4.1.3 repaired approved `prettytable`; empty-scene headless now fails on `hid`.
- Results: `allgaits-isaaclab-py311` created with Python 3.11.15; Isaac Lab `v2.3.2` installed with Isaac Sim 5.1.0 and Torch `2.7.0+cu128`; import passed with temporary `OMNI_KIT_ACCEPT_EULA=YES`; Torch tensor smoke passed; `flatdict` / `gymnasium` / `prettytable` were repaired; empty-scene failed on `hid`.
- Next step: approve or reject a narrow dependency repair plan for the existing env.

## P4.1.1 Isaac Lab EULA Path Guard Retry

- Goal: record user EULA acceptance, avoid Unicode path risk with an ASCII symlink, retry import/Torch/headless gates, and proceed to Go2 only if headless passes.
- Current status: failed_empty_scene_dependency_gate.
- EULA gate: done.
- Path encoding guard: done.
- Torch Blackwell smoke: done.
- Empty scene headless: failed.
- Go2 URDF normalization: skipped.
- Go2 URDF import smoke: skipped.
- Results: `/home/kaiwen/allgaits_workspace` points to the canonical Windows workspace; malformed path scan found no matches; import and Torch CUDA passed; empty scene failed with missing `flatdict` and `gymnasium`.
- Safety: no shell profile edits, no reinstall, no training, no long simulation, no real robot control.
- Next step: fix Isaac Lab headless dependency gate after explicit user approval.

## P4.1.2 Isaac Lab Narrow Dependency Repair Headless Go2 Gate

- Goal: install only approved missing dependencies in `allgaits-isaaclab-py311`, recheck import/Torch, retry empty-scene headless, and proceed to Go2 only if headless passes.
- Current status: failed_missing_next_dependency.
- Dependency repair: done_for_approved_dependencies.
- Packages directly installed: `flatdict==4.0.1`, `gymnasium==1.2.1`; approved fallback `setuptools<82` and `wheel` was used for `flatdict`.
- Resolver side effects: `packaging` changed to `26.2`, and `gymnasium` installed `cloudpickle` and `farama-notifications`; `pip check` reports packaging conflicts.
- Import recheck: done.
- Torch Blackwell smoke recheck: done.
- Empty scene headless: failed on `prettytable`.
- Go2 URDF normalization: skipped.
- Go2 URDF import smoke: skipped.
- Safety: no `sudo`, `apt`, system CUDA/driver/ROS2 changes, shell profile edits, conda env recreation, broad reinstall, training, long simulation, or real robot control.
- Next step: another narrow dependency gate only after user approval.

## P4.1.3 Isaac Lab PrettyTable Narrow Repair Headless Go2 Retry

- Goal: install only local Isaac Lab `setup.py` confirmed `prettytable==3.3.0`, recheck dependency state, import, Torch CUDA, and empty-scene headless, then proceed to Go2 only if headless passes.
- Current status: failed_missing_next_dependency.
- PrettyTable repair: done.
- Direct package installed: `prettytable==3.3.0`.
- `wcwidth`: already present as `0.7.0`; not installed this round.
- Resolver conflicts: `packaging==26.2` and `psutil==7.2.2` conflicts remain documented and unrepaired.
- Import recheck: done.
- Torch Blackwell smoke recheck: done.
- Empty scene headless: failed on `hid`.
- Go2 URDF normalization: skipped.
- Go2 URDF import smoke: skipped.
- Safety: no `sudo`, `apt`, system CUDA/driver/ROS2 changes, shell profile edits, conda env recreation, broad reinstall, packaging/psutil repair, training, long simulation, or real robot control.
- Next step: another narrow dependency gate only after user approval and dependency evidence review.

## P4.2 Go2 URDF Asset Audit

- Goal: validate user-provided Go2 URDF archive before import or control integration.
- Current status: done.
- Results: SHA256 `690d6863813cd2854c90e0afef3cc8102e3613c91e8f53e4850b85be916852c5`; robot `go2_description`; 29 links; 28 joints; 12 revolute/movable; 16 fixed; 7 DAE meshes present; package license BSD.
- Risk: config YAML contains `Fl_thigh_joint` but the URDF uses `FL_thigh_joint`.
- Next step: normalize or bypass config YAML before port control integration.

## P4.2 Go2 URDF Normalization

- Goal: create a generated normalized URDF copy without modifying the original archive or source URDF.
- Current status: skipped_empty_scene_headless_missing_next_dependency.
- Reason: gated behind empty-scene headless success; P4.1.3 empty-scene failed on missing `hid`.
- Planned output: `$WORKSPACE_ROOT/external/assets/go2_urdf/normalized/go2_description_normalized.urdf`.
- Next step: run after Isaac Lab import and empty-scene headless pass.

## P4.3 Go2 URDF Import Smoke

- Goal: use official Isaac Lab/Isaac Sim URDF importer to parse and optionally convert Go2 to USD.
- Current status: skipped_empty_scene_headless_missing_next_dependency.
- Reason: Isaac Lab import and Torch CUDA passed, approved dependency repairs completed, but empty-scene headless did not pass because `hid` is missing.
- Next step: run only after empty-scene dependency gate passes.

## P5 AllGaits CPG-to-IsaacLab Task Design

- Goal: design the Isaac Lab task interface that preserves AllGaits CPG action semantics and Go2 mapping.
- Current status: waiting.
- Next step: wait for P4.1 and P4.3.

## P6 Small-Scale RL Smoke Training

- Goal: after task design, run a small RL smoke only if explicitly approved.
- Current status: blocked_until_user_explicit_approval_and_resource_review.
- Next step: no RL training in P4.

## P7 Paper Experiment Reproduction Under Port

- Goal: reproduce main AllGaits training and evaluation.
- Input: validated simulator, PPO, reward, randomization, gait/style sweeps.
- Output: COT, angular velocity, joint acceleration, gait-style sweep results.
- Acceptance: documented deviations, seeds, hardware limits, and all outputs stored in `WORKSPACE_ROOT`.
- Current status: not_started.
- Risks: 4096-env training may exceed memory/GPU compatibility limits.
- Next step: scale from 512 to 1024/2048/4096 only after smoke success.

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

PLAN statuses:

- P4.1.4 hidapi repair: `done`.
- P4.1.x dependency autogate: `partial_done_then_manual_review_timeout`.
- P4.1.x empty scene headless: `manual_review_timeout_after_startup`.
- P4.2 Go2 URDF normalization: `skipped_empty_scene_not_passed`.
- P4.3 Go2 URDF import/USD smoke: `skipped_empty_scene_not_passed`.
- P5 AllGaits CPG-to-IsaacLab task design: `skipped_gate_not_met`.
- P6.0 official training stack smoke: `skipped_empty_scene_not_passed`.
- P6.0 AllGaits-Go2 reset/step smoke: `skipped_task_not_registered`.
- P6.0 AllGaits-Go2 simulated micro-training smoke: `skipped_task_not_registered`.
- P6.1 small-scale RL smoke training: `not_started`, requires separate explicit approval.
- P6.paper-scale training: `forbidden_current_hardware_policy`.
- Performance claims: `forbidden_until_real_training_and_evaluation`.
- Real robot deployment: `forbidden_until_separate_safety_plan_and_user_approval`.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Isaac Lab Finite Empty Scene Shutdown And Go2 Gate

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P3.2 strict Go1/legged_gym integration: `cancelled/no_go`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.4 dependency autogate: `done`
- P4.1.4 official create_empty: `manual_review_clean_start_timeout_candidate`
- P4.1.5 finite empty scene shutdown: `failed`
- P4.1.5 official timeout reinterpretation: `still_unknown`
- P4.2 Go2 URDF normalization: `skipped`
- P4.3 Go2 URDF import/USD smoke: `skipped`
- P5 AllGaits CPG-to-IsaacLab task design: `skipped`
- P6 simulated micro-training smoke: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`

Evidence:

- Isaac Lab import recheck: `passed`
- Torch Blackwell smoke recheck: `passed`
- Finite empty-scene shutdown: `finite_empty_scene_timeout`
- Runtime reached AppLauncher and SimulationContext-related output but did not reach finite setup-complete or JSON output.
- No Go2 normalization/import, P5 skeleton, P6 smoke, training, viewer run, or real robot control was started.

Next step: debug the finite empty-scene shutdown/runtime gate before Go2 asset import.

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Empty Scene Runtime Isolation

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P3.2 strict Go1/legged_gym integration: `cancelled/no_go`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.5 finite empty scene shutdown: `failed_finite_empty_scene_timeout`
- P4.1.6 progressive empty scene debug: `blocked`
- P4.1.6 AppLauncher-only: `done`
- P4.1.6 SimulationContext-only: `done`
- P4.1.6 reset-only: `timeout`
- P4.1.6 one-step: `skipped`
- P4.1.6 twenty-step: `skipped`
- Empty scene gate: `blocked_at_reset`
- P4.2 Go2 URDF normalization: `waiting_empty_scene_gate`
- P4.3 Go2 URDF import/USD smoke: `waiting_empty_scene_gate`
- P5: `waiting_go2_asset_gate`
- P6: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`

Next step: focused reset debug.

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
<!-- P4_1_7_RESET_RUNTIME_VARIANT_DEBUG:START -->

## P4.1.7 Isaac Lab Reset Runtime Variant Debug

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.6 progressive empty scene debug: `blocked_at_reset`
- P4.1.7 reset runtime variant debug: `partial_blocked`
- P4.1.7 default reset: `timeout`
- P4.1.7 no-camera reset: `timeout`
- P4.1.7 no-render reset: `timeout`
- P4.1.7 warmup reset: `timeout`
- P4.1.7 CPU reset: `done`
- P4.1.7 CUDA reset: `skipped_wsl_exec_unavailable`
- P4.1.7 CPU/non-GPU physics alias reset: `skipped_wsl_exec_unavailable`
- P4.1.7 first successful reset variant: `cpu_device_reset`
- P4.1.7 one-step confirmation: `skipped_wsl_exec_unavailable`
- Empty scene gate: `reset_passed_step_unconfirmed_wsl_exec_unavailable`
- P4.2 Go2 URDF normalization: `waiting_empty_scene_gate`
- P4.3 Go2 URDF import/USD smoke: `waiting_empty_scene_gate`
- P5: `waiting_go2_asset_gate`
- P6: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`

Evidence:

- Default CUDA reset, no-camera reset, no-render reset, and warmup-then-reset all reached `before_reset` and then timed out with PhysX GPU solver and broadphase fallback warnings.
- `SimulationCfg(device="cpu")` reached `after_reset`; `close_called=true`, `close_returned=false`.
- No fatal error, OOM, traceback, CUDA exception, or metadata-confirmed missing dependency was found.
- Remaining runtime validation is CPU one-step confirmation after WSL exec becomes available.

<!-- P4_1_7_RESET_RUNTIME_VARIANT_DEBUG:END -->

<!-- P4_1_8_CPU_STEP_CONFIRMATION_GATE:START -->

## P4.1.8 CPU One-Step Twenty-Step Confirmation Gate

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.7 reset runtime variant debug: `cpu_reset_passed_step_unconfirmed_wsl_exec_unavailable`
- P4.1.8 CPU one-step confirmation: `done`
- P4.1.8 CPU twenty-step confirmation: `done`
- P4.1.8 shutdown close status: `close_hang_controlled`
- Empty scene gate: `cpu_steps_passed_shutdown_hang_controlled`
- GPU reset: `unresolved_blocked_at_reset_after_physx_gpu_pipeline_warnings`
- P4.2 Go2 URDF normalization: `waiting_empty_scene_gate_or_cpu_constraints`
- P4.3 Go2 URDF import/USD smoke: `waiting_clean_shutdown_or_cpu_import_policy`
- P5: `waiting_go2_asset_gate`
- P6: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`

Evidence:

- CPU one-step: `reset_success=true`, `step_count_completed=1`, `close_called=true`, `close_returned=false`.
- CPU twenty-step: `reset_success=true`, `step_count_completed=20`, `close_called=true`, `close_returned=false`.
- `timeout -k` controlled cleanup and no exact debug-script leftover remained.
- WSL exec remained healthy after the runs and reached `WSL_EXEC_OK`.

Next step: run a shutdown/cleanup gate before Isaac-based Go2 import. Pure Go2 URDF normalization can be allowed as asset processing under CPU-only route constraints.

<!-- P4_1_8_CPU_STEP_CONFIRMATION_GATE:END -->

<!-- P4_1_9_CPU_SHUTDOWN_POLICY_GO2_NORMALIZATION:START -->

## P4.1.9 CPU Shutdown Policy And Pure Go2 Normalization

- P3 strict Isaac Gym: `blocked_on_torch_sm120`
- P4 Isaac Lab engineering port: `in_progress`
- P4.1.8 CPU one-step confirmation: `done`
- P4.1.8 CPU twenty-step confirmation: `done`
- P4.1.8 shutdown close status: `close_hang_controlled_by_timeout`
- P4.1.9 shutdown cleanup policy: `done`
- P4.1.9 process-isolated CPU smoke: `controlled_termination_required`
- P4.2 pure Go2 URDF normalization: `done`
- P4.3 Isaac-based Go2 import/USD smoke: `waiting_shutdown_policy_and_cpu_constraints`
- P5: `waiting_go2_asset_gate`
- P6: `skipped_this_round`
- RL training: `blocked_until_user_explicit_approval_and_resource_review`

Evidence:

- Child wrote CPU reset/20-step success JSON before close.
- `simulation_app.close()` did not return.
- Parent terminated only the child process group and verified no exact leftover child process remained.
- WSL exec remained healthy after the gate.
- Pure Go2 URDF normalization passed and generated the normalized copy under workspace external assets.

Next step: authorize Isaac-based Go2 import only under parent/child isolation and timeout policy, or run one more shutdown-specific debug if desired.

<!-- P4_1_9_CPU_SHUTDOWN_POLICY_GO2_NORMALIZATION:END -->
# 2026-05-31 P5/P6 status update

- P3 strict Isaac Gym: blocked_on_torch_sm120.
- P3.2 strict Go1/legged_gym integration: cancelled/no_go.
- P4 Isaac Lab engineering port: in_progress.
- P4.1.9 shutdown cleanup policy: process_isolated_controlled_termination_required.
- P4.2 pure Go2 URDF normalization: done.
- P4.3 Isaac-based Go2 import/USD smoke: passed_cpu_parent_child_one_step.
- P5 AllGaits CPG-to-IsaacLab task design: done.
- P5 adapter skeleton: done.
- P5 CPG adapter dry-run: done.
- P5.1 Go2 asset reset/step smoke: done.
- P6.0 official training stack smoke: skipped_dependency_missing.
- P6.0 AllGaits-Go2 reset/step smoke: skipped_task_not_registered.
- P6.0 AllGaits-Go2 simulated micro-training smoke: skipped_task_not_registered.
- P6.1 small-scale controlled RL smoke: not_started, requires separate explicit approval.
- P6.paper-scale training: forbidden_current_hardware_policy.
- Performance claims: forbidden_until_real_training_and_evaluation.
- Real robot deployment: forbidden_until_separate_safety_plan_and_user_approval.

## 2026-05-31 P6.1 status update

- P3 strict Isaac Gym: blocked_on_torch_sm120.
- P3.2 strict Go1/legged_gym integration: cancelled/no_go.
- P4 Isaac Lab engineering port: in_progress.
- P4.3 Isaac-based Go2 import/USD smoke: passed_cpu_parent_child_one_step.
- P5 AllGaits CPG-to-IsaacLab task design: done.
- P5 adapter skeleton: done.
- P5 CPG adapter dry-run: done.
- P5.1 Go2 asset reset/step smoke: done.
- P6.1 task registration gate: done_static_metadata_only.
- P6.1 trainer backend gate: blocked_missing_rsl_rl_rl_games_skrl.
- P6.1 official training stack smoke: skipped_dependency_missing.
- P6.1 AllGaits-Go2 task registration smoke: done_static_only.
- P6.1 AllGaits-Go2 reset/step smoke: skipped_no_ik_pd_command_path.
- P6.1 AllGaits-Go2 simulated micro-training: skipped_no_ik_pd_command_path.
- P6.2 IK/PD command path design: recommended_next.
- P6.2 small controlled RL smoke: not_started, requires separate explicit approval.
- P6.paper-scale training: forbidden_current_hardware_policy.
- Performance claims: forbidden_until_real_training_and_evaluation.
- Real robot deployment: forbidden_until_separate_safety_plan_and_user_approval.

AllGaits-Go2 micro-training remains blocked until action-to-joint command path is designed and validated.

## 2026-05-31 P6.2 status update

- P3 strict Isaac Gym: blocked_on_torch_sm120.
- P3.2 strict Go1/legged_gym integration: cancelled/no_go.
- P4 Isaac Lab engineering port: in_progress.
- P4.3 Isaac-based Go2 import/USD smoke: passed_cpu_parent_child_one_step.
- P5 AllGaits CPG-to-IsaacLab task design: done.
- P5 adapter skeleton: done.
- P5 CPG adapter dry-run: done.
- P5.1 Go2 asset reset/step smoke: done.
- P6.1 task registration gate: done_static_metadata_only.
- P6.1 trainer backend gate: blocked_missing_rsl_rl_rl_games_skrl.
- P6.1 AllGaits-Go2 task registration smoke: done_static.
- P6.1 AllGaits-Go2 reset/step smoke: skipped_no_ik_pd_command_path.
- P6.1 AllGaits-Go2 simulated micro-training: skipped_no_ik_pd_command_path.
- P6.2 IK/PD command path design: done.
- P6.2 FK/IK offline validation: done.
- P6.2 CPG-to-IK joint target dry-run: done.
- P6.2 Isaac joint target API audit: done.
- P6.2 Go2 joint target smoke: done.
- P6.3 AllGaits-Go2 commanded reset/step: not_started, requires P6.2 pass.
- P6.4 small controlled RL smoke: not_started, requires separate explicit approval.
- P6.paper-scale training: forbidden_current_hardware_policy.
- Performance claims: forbidden_until_real_training_and_evaluation.
- Real robot deployment: forbidden_until_separate_safety_plan_and_user_approval.

P6.2 only proves that the offline command path and a neutral Isaac joint target
smoke can run under the engineering-port safety policy. It does not prove
locomotion, convergence, policy quality, paper figures, COT, or real robot
safety.

## 2026-05-31 P6.3 status update

- P3 strict Isaac Gym: blocked_on_torch_sm120.
- P3.2 strict Go1/legged_gym integration: cancelled/no_go.
- P4 Isaac Lab engineering port: in_progress.
- P4.3 Isaac-based Go2 import/USD smoke: passed_cpu_parent_child_one_step.
- P5 AllGaits CPG-to-IsaacLab task design: done.
- P5 adapter skeleton: done.
- P5 CPG adapter dry-run: done.
- P5.1 Go2 asset reset/step smoke: done.
- P6.1 task registration gate: done_static_metadata_only.
- P6.1 trainer backend gate: blocked_missing_rsl_rl_rl_games_skrl.
- P6.1 AllGaits-Go2 task registration smoke: done_static.
- P6.1 AllGaits-Go2 reset/step smoke: skipped_no_ik_pd_command_path.
- P6.1 AllGaits-Go2 simulated micro-training: skipped_no_ik_pd_command_path.
- P6.2 IK/PD command path design: done.
- P6.2 FK/IK offline validation: done.
- P6.2 CPG-to-IK joint target dry-run: done.
- P6.2 Isaac joint target API audit: done.
- P6.2 Go2 joint target smoke: done.
- P6.3 AllGaits-Go2 commanded reset/step: done.
- P6.3 neutral hold: done.
- P6.3 tiny perturbation: done.
- P6.3 single gait commanded smoke: done.
- P6.3 all-9-gait commanded snapshot: done.
- P6.4 small controlled RL smoke: not_started, requires separate explicit approval.
- P6.4 trainer backend gate: not_started, requires separate explicit approval.
- P6.paper-scale training: forbidden_current_hardware_policy.
- Performance claims: forbidden_until_real_training_and_evaluation.
- Real robot deployment: forbidden_until_separate_safety_plan_and_user_approval.

P6.3 only proves bounded joint-position command snapshots can be applied and
stepped in CPU-only Isaac Lab under parent/child cleanup. It does not prove
locomotion, training readiness, convergence, COT, paper figures, or real robot
safety.

## 2026-06-02 P6.4.4 To P6.5 Megarun Status Update

- P6.4 trainer backend gate: done_rsl_rl_available.
- P6.4 official training stack smoke: passed_cartpole_direct_cpu_1env_1iter.
- P6.4 AllGaits-Go2 RL env reset/step smoke: done.
- P6.4 AllGaits-Go2 micro-training smoke: skipped_task_registration_unclear.
- P6.4.1 trainer-compatible env integration: done_after_megarun.
- P6.4.2 warp import / RSL-RL config compatibility: partial_warp_fixed_blocked_by_pxr_import.
- P6.4.3 pxr import / RSL-RL entrypoint compatibility: resolved_after_megarun_applauncher_bootstrap.
- P6.4.4 local Isaac Sim pxr provider / AppLauncher bootstrap: done.
- P6.4.4 pxr visibility: after_applauncher_only.
- P6.4.4 fix path: applauncher_bootstrap_wrapper.
- P6.4.1 RSL-RL config discovery: done_after_megarun.
- P6.4.1 trainer-compatible env reset/step: done_after_megarun.
- P6.5 readiness: ready_and_used_by_megarun.
- P6.5 small controlled training smoke: done.
- P6.paper-scale training: forbidden_current_hardware_policy.
- Performance claims: forbidden_until_real_training_and_evaluation.
- Real robot deployment: forbidden_until_separate_safety_plan_and_user_approval.

P6.5 only proves a 1-env/1-iteration training loop can start and exit. It does
not prove locomotion, gait learning, COT, AllGaits paper experiments, or real
robot safety.

## 2026-06-02 P6.6/P7/P8 Megarun Status Update

- P6.5 small controlled training smoke: done.
- P6.6 closure/evidence package: partial_blocked_by_wsl_exec_unavailable.
- P7 evaluation/logging harness: skipped_wsl_exec_unavailable.
- P8 small controlled training smoke: skipped_readiness_false.
- P8-A 1-env/3-iteration smoke: skipped_not_run.
- P8-B/P8-C optional expansion: skipped_P8_A_not_run.
- P9 paper-scale training: not_started, separate high-risk authorization required.
- Real robot deployment: forbidden_until_separate_safety_plan.

This round did not run Isaac, P7 rollout, P8 training, package installation, or
dependency repair. The only hard blocker was WSL command execution timing out.
The project status remains: engineering-port minimum training-loop smoke
completed previously; P6.6/P7/P8 extension partially completed as blocker
documentation only.
