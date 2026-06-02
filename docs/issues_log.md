# Issues Log

## Issue_20260602_1451_p6_5_raw_policy_action_out_of_range

- Status: fixed_in_megarun.
- Area: P6.5 small controlled RSL-RL smoke / action bounds.
- Symptom: P6.5 reached env creation, runner creation, and `runner.learn()`, but
  failed before optimizer/PPO update because the initial RSL-RL policy emitted
  `mu` outside `[1.0, 2.0]`.
- Error text: `ValueError: mu values must be in [1.0, 2.0]`.
- Resolution: kept `validate_action()` strict, added `clip_action_to_spec()`,
  and used it only in the trainer DirectRLEnv before converting incoming
  trainer actions to safe joint commands.
- Verification: focused unit/static tests passed, trainer-compatible reset/step
  rerun passed, and P6.5 1-env / 1-iteration smoke then passed.

## Issue_20260602_1330_p6_4_3_pxr_provider_not_confirmed Megarun Closure

- Status: resolved_by_applauncher_bootstrap.
- Resolution: P6.4.4 confirmed local Isaac Sim extension-cache provider paths
  and verified `pxr` visibility after AppLauncher. No standalone pxr/USD package
  was installed.

## Issue_20260602_1330_p6_4_3_pxr_provider_not_confirmed

- Status: open
- Area: P6.4.3 RSL-RL config discovery / pxr import path
- Symptom: RSL-RL config discovery still fails when importing the registered env cfg and agent cfg entry points.
- Error text: `ModuleNotFoundError: No module named 'pxr'`
- Trigger: `python3 scripts/test_rsl_rl_config_discovery_smoke.py` in `allgaits-isaaclab-py311` after the P6.4.2 `warp-lang` fix.
- Evidence: `reports/p6_4_3/pxr_import_entrypoints.md`, `reports/p6_4_3/pxr_import_dependency_audit.md`, and `logs/p6_4_3/rsl_rl_config_discovery_before_pxr_fix.log`.
- Initial judgement: system Python, direct conda Python, and `isaaclab.sh -p` all lack direct `pxr.Usd` / `pxr.UsdGeom` visibility. Local metadata does not confirm a safe standalone `pxr`, `usd-core`, `openusd`, or `usd-python` install. Lazy-importing the real cfg entry points would fake trainer compatibility.
- Resolution: not resolved in this round. No pxr/USD package install, broad repair, `packaging` repair, `psutil` repair, PPO update, micro-training, checkpoint, or real robot control was performed.
- Next action: local Isaac Sim pxr provider or AppLauncher bootstrap path investigation under a separate gate.
- Obsidian note: `05_Issues/Issue_20260602_1330_p6_4_3_pxr_provider_not_confirmed.md`

## Issue_20260602_1246_p6_4_2_rsl_rl_config_discovery_missing_pxr

- Status: open
- Area: P6.4.2 RSL-RL config discovery after warp fix
- Symptom: `warp-lang==1.14.0` was installed after local metadata confirmation and `import warp` passed, but RSL-RL config discovery still failed when importing env cfg and agent cfg entry points.
- Error text: `ModuleNotFoundError: No module named 'pxr'`
- Trigger: `python3 scripts/test_rsl_rl_config_discovery_smoke.py` in `allgaits-isaaclab-py311` after the warp fix.
- Evidence: `reports/p6_4_2/rsl_rl_config_discovery_after_warp_fix_traceback.md` and `logs/p6_4_2/rsl_rl_config_discovery_after_warp_fix.log`.
- Initial judgement: P6.4.2 fixed the metadata-confirmed `warp` blocker but exposed a new entry point import blocker. This is not a training failure.
- Resolution: not resolved in this round. No non-warp dependency install, broad repair, `packaging` repair, `psutil` repair, PPO update, micro-training, checkpoint, or real robot control was performed.
- Next action: separate RSL-RL entry point compatibility / `pxr` dependency metadata investigation gate.
- Obsidian note: `05_Issues/Issue_20260602_1246_p6_4_2_rsl_rl_config_discovery_missing_pxr.md`

## Issue_20260602_1208_p6_4_1_runtime_resume_rsl_rl_warp_missing

- Status: open
- Area: P6.4.1 RSL-RL config discovery / trainer-compatible env runtime gate
- Symptom: WSL command execution recovered, Isaac Lab import passed, Torch smoke passed, and `rsl_rl` imported, but RSL-RL config discovery failed when importing the registered env cfg and agent cfg entry points.
- Error text: `ModuleNotFoundError: No module named 'warp'`
- Trigger: `python3 scripts/test_rsl_rl_config_discovery_smoke.py` in `allgaits-isaaclab-py311`.
- Evidence: `reports/p6_4_1/rsl_rl_config_discovery_smoke.json` and `logs/p6_4_1_resume/rsl_rl_config_discovery_smoke_resume.log`.
- Initial judgement: this is a config compatibility/runtime dependency blocker, not a training failure. The trainer-compatible reset/step smoke was skipped because discovery failed first.
- Resolution: not resolved in this round. No package install, package repair, `warp-lang` install, `packaging` repair, `psutil` repair, PPO update, micro-training, checkpoint, or real robot control was performed.
- Next action: RSL-RL config compatibility fix for the missing `warp` import path, under a separate approved gate if package repair is required.
- Obsidian note: `05_Issues/Issue_20260602_1208_p6_4_1_runtime_resume_rsl_rl_warp_missing.md`

## Issue_20260601_1020_p6_4_micro_training_skipped_static_task

- Status: open
- Area: P6.4 AllGaits-Go2 micro-training gate
- Symptom: all prerequisite smokes except trainer-compatible task registration passed, but micro-training was skipped.
- Trigger: `AllGaits-Go2-RL-Smoke-v0` is a static/runtime skeleton, not an Isaac Lab `DirectRLEnv` registration usable by the official RSL-RL trainer.
- Initial judgement: do not fake trainer integration to run PPO.
- Resolution: record `skipped_task_registration_unclear`; next work should implement or explicitly reject a real trainer-compatible environment adapter.
- Verification: static smoke and reset/step smoke passed; no micro-training command was run.

## Issue_20260601_1010_p6_4_isaac_telemetry_residual

- Status: mitigated
- Area: Isaac Lab runtime cleanup
- Symptom: `omni.telemetry.transmitter` remained alive after official training stack smoke and RL env reset/step smoke.
- Trigger: Isaac Sim helper process outlived the bounded smoke command.
- Initial judgement: not a trainer or simulation process, but should not remain after the gate.
- Resolution: targeted cleanup of the exact telemetry PID after each run; no unrelated process was killed.
- Verification: post-cleanup process scans showed no Isaac/training child process remaining.

## P4.3 Go2 Import/USD Smoke

- Status: no new blocker issue.
- Area: Isaac Lab engineering port asset gate.
- Result: normalized Go2 URDF converted to USD, spawned, reset, and completed one CPU step under parent/child isolation.
- Remaining known issue: clean close still does not return; controlled parent termination remains required.
- Remaining known issue: GPU/default reset path remains blocked after PhysX GPU pipeline warnings.
- Obsidian note: `04_Reproduction_Log/P4_3_Go2_Import_USD_CPU_Isolated_Log.md`

## Issue_20260530_1520_wsl_parallel_timeout

- Status: mitigated
- Area: WSL command execution from Codex Windows host
- Symptom: parallel `wsl.exe` calls timed out with WSL service errors during initial reconnaissance.
- Trigger: running multiple WSL shell commands concurrently from PowerShell.
- Initial judgement: WSL service is sensitive to concurrent startup calls in this desktop context.
- Resolution: use serial `wsl.exe -d Ubuntu-22.04 -- bash -lc ...` commands for audit and bootstrap.
- Verification: subsequent serial `git`, bootstrap, and environment audit commands succeeded.
- Obsidian note: `05_Issues/Issue_20260530_1520_wsl_parallel_timeout.md`

## Issue_20260530_1530_local_pdf_parser_missing

- Status: open
- Area: paper extraction
- Symptom: current WSL Python lacks `PyPDF2`, `pypdf`, `pdfminer`, and `fitz`.
- Trigger: checking local PDF extraction libraries.
- Initial judgement: first-stage paper notes can use OpenReview PDF text and local PDF existence; local page-exact extraction needs an approved dependency later.
- Resolution: no install in P0. Use OpenReview PDF text for the initial decomposition.
- Verification: paper facts were transcribed from OpenReview PDF text, not guessed.
- Obsidian note: `05_Issues/Issue_20260530_1530_local_pdf_parser_missing.md`

## Issue_20260530_1540_pytest_path

- Status: fixed
- Area: Python test discovery
- Symptom: `pytest` executable was not on PATH; `python3 -m pytest` ran pytest 6.2.5 but could not import `allgaits` because the `pythonpath` pyproject option was unknown to this version.
- Trigger: running stage-verification tests.
- Initial judgement: the repository uses a `src/` layout, and this WSL pytest version needs explicit test-time path insertion unless the package is installed.
- Resolution: added `tests/conftest.py` to prepend `REPO_ROOT/src` to `sys.path`.
- Verification: rerun `python3 -m pytest`.
- Obsidian note: `05_Issues/Issue_20260530_1540_pytest_path.md`

## Issue_20260530_1545_matplotlib_axes3d_warning

- Status: mitigated
- Area: plotting scripts
- Symptom: Matplotlib warns that `Axes3D` cannot be imported, likely due to mixed system/user Matplotlib packages.
- Trigger: running `scripts/plot_gait_timings.py` and `scripts/smoke_cpg.py`.
- Initial judgement: non-blocking because this project only uses 2D plots in the first-stage scripts.
- Resolution: filtered this specific warning in the two scripts.
- Verification: rerun plotting/smoke scripts.
- Obsidian note: `05_Issues/Issue_20260530_1545_matplotlib_axes3d_warning.md`

## Issue_20260530_1650_fig3_timing_mapping

- Status: fixed
- Area: paper-code consistency
- Symptom: Amble timing in `src/allgaits/gaits.py` used `[FR, FL, HR, HL]=[0.5, 0.0, 0.7, 0.2]`, but the user-supplied Fig. 3 raw 2x2 timing is `[[0.5, 0.0], [0.3, 0.8]]` and maps to `[0.5, 0.0, 0.3, 0.8]` under `[[FR, FL], [HR, HL]]`.
- Trigger: P1.1 paper-code consistency audit.
- Initial judgement: first-round code transcribed Amble hind-leg values incorrectly.
- Resolution: corrected Amble, added explicit Fig. 3 raw timing constants, added mapping docs and tests.
- Verification: `python3 -m pytest` and `python3 scripts/audit_gait_matrices.py`.
- Obsidian note: `05_Issues/Issue_20260530_1650_fig3_timing_mapping.md`

## Issue_20260530_1730_b_traceability_subagent_timeout

- Status: mitigated
- Area: multi-agent workflow
- Symptom: Subagent B did not return after two 10-minute waits.
- Trigger: longtask paper claim traceability delegation.
- Initial judgement: the main task had enough independent evidence from Subagent A plus repo docs to proceed.
- Resolution: closed Subagent B, recorded this issue, and completed claim traceability in Integration Worker.
- Verification: `docs/paper_claim_traceability.md` and workspace report generated.
- Obsidian note: `05_Issues/Issue_20260530_1730_b_traceability_subagent_timeout.md`

## Issue_20260530_1735_shell_workspace_variable_expansion

- Status: mitigated
- Area: Windows-to-WSL command quoting
- Symptom: a WSL command intended to use `WORKSPACE_ROOT` expanded to `/papers` and failed with permission denied.
- Trigger: cross-shell command string with `$WORKSPACE_ROOT` crossing PowerShell and WSL quoting boundaries.
- Initial judgement: command quoting was unsafe; no target project files were overwritten.
- Resolution: used Python standard library path handling to archive the PDF safely without shell variable interpolation.
- Verification: archived PDF exists and SHA256 matches expected value.
- Obsidian note: `05_Issues/Issue_20260530_1735_shell_workspace_variable_expansion.md`

## Issue_20260530_1740_conda_path_uncertain

- Status: open
- Area: Isaac Gym feasibility
- Symptom: first audit summary reported conda availability, but raw audit output and Subagent C indicate `conda` may not be on PATH.
- Trigger: P3 feasibility review.
- Initial judgement: do not assume conda is usable until command path is verified.
- Resolution: record in `docs/conda_env_plan.md` and user confirmation checklist; do not alter shell config.
- Verification: pending P3.1 user approval.
- Obsidian note: `05_Issues/Issue_20260530_1740_conda_path_uncertain.md`

## Issue_20260530_1828_shell_grep_regex_split

- Status: mitigated
- Area: QA command safety
- Symptom: a `git grep` safety scan containing pipe characters was split by cross-shell quoting and attempted to run bare `git clone`, `wget`, `curl`, `apt install`, `conda`, and related commands.
- Trigger: Windows-to-WSL `bash -lc` command with an untrusted regex containing `|`.
- Error text: commands failed with missing URL/repository/no permission or command-not-found messages.
- Initial judgement: no download, installation, environment creation, training, or system modification occurred, but the command form violated the longtask safety boundary.
- Resolution: stop using pipe-regex shell grep across the Windows/WSL boundary; use Python file scanning for safety checks.
- Verification: final QA uses Python read-only scans and `git diff --check`; no tracked large/PDF/secret files are present.
- Obsidian note: `05_Issues/Issue_20260530_1828_shell_grep_regex_split.md`

P3.1 recurrence note: a submit-safety `git grep` command with a pipe-regex again crossed Windows/WSL quoting incorrectly and invoked bare `apt` help output. No `apt install`, package mutation, download, or system change occurred. Final safety scanning uses Python read-only file scanning instead.

## Issue_20260530_1945_isaacgym_import_libpython

- Status: open
- Area: strict Isaac Gym import gate
- Symptom: `conda run -n allgaits-igym-py38 python scripts/test_isaacgym_import.py` failed during `import isaacgym`.
- Error text: `ImportError: libpython3.8.so.1.0: cannot open shared object file: No such file or directory`
- Trigger: Isaac Gym Preview 4 `gym_38.so` binding import inside the newly created Python 3.8 conda environment.
- Evidence: the environment contains `/home/kaiwen/miniconda3/envs/allgaits-igym-py38/lib/libpython3.8.so.1.0`, but the loader did not find it during this run.
- Secondary risk: PyTorch 2.4.1+cu121 warned that RTX 5080 `sm_120` is not supported by the installed wheel.
- Initial judgement: P3.1 strict Isaac Gym route is blocked at `import_failed`; do not run headless samples, Go1 integration, or training.
- Resolution: not resolved in this round. No `sudo`, `apt`, system CUDA, shell profile edit, or loader-path workaround was attempted.
- Verification: `reports/isaacgym_import_test.json` records `status: fail`; headless result was marked skipped.
- Obsidian note: `05_Issues/Issue_20260530_1945_isaacgym_import_libpython.md`

P3.1.1 closure note: this issue is mitigated for command-scoped execution. `libpython3.8.so.1.0` exists in the conda env, `ldd gym_38.so` showed it as not found, and temporary `LD_LIBRARY_PATH=$CONDA_PREFIX/lib` fixed `import isaacgym` and `import isaacgym.gymapi`. The final strict-route blocker moved to `Issue_20260530_2027_isaacgym_torch_sm120`.

## Issue_20260530_2027_isaacgym_torch_sm120

- Status: open
- Area: strict Isaac Gym closure gate / PyTorch CUDA compatibility
- Symptom: minimal CUDA tensor smoke test failed on RTX 5080 after Isaac Gym import was fixed by `LD_LIBRARY_PATH`.
- Error text: `RuntimeError: CUDA error: no kernel image is available for execution on the device`
- Trigger: `torch.ones((8,), device="cuda")` in `scripts/test_torch_cuda_smoke.py`.
- Evidence: `torch 2.4.1+cu121`, `torch.version.cuda=12.1`, GPU `NVIDIA GeForce RTX 5080 Laptop GPU`, capability `[12, 0]`.
- Initial judgement: strict Isaac Gym route is blocked on `sm_120` before official headless sample or PhysX GPU simulation.
- Resolution: not resolved in this round. No `pip install`, `conda install`, system CUDA changes, driver changes, or Isaac Lab install were attempted.
- Verification: `reports/torch_cuda_sm120_smoke.json` records `status: fail`.
- Obsidian note: `05_Issues/Issue_20260530_2027_isaacgym_torch_sm120.md`

## Issue_20260530_2100_isaaclab_wsl_memory_below_minimum

- Status: resolved_for_install_import_headless_under_user_24g_policy
- Area: Isaac Lab engineering port install gate
- Symptom: local WSL exposes about 15 GiB RAM.
- Trigger: P4 Isaac Lab preflight before creating `allgaits-isaaclab-py311`.
- Evidence: official Isaac Sim 5.1 requirements list 32 GB minimum RAM; local `free -h` reports about 15 GiB.
- Initial judgement: stop before conda environment creation and Isaac Lab/Isaac Sim install. The previous wording `isaaclab_install_failed` was incorrect because installation had not started; corrected failure type is `blocked_by_wsl_memory_preflight`.
- Resolution: user updated WSL memory policy and explicitly accepted about 24 GB WSL RAM plus 64 GB swap only for install/import/headless/asset smoke. Current WSL `MemTotal` is about 23.47 GiB and swap is about 64 GiB.
- Verification: `logs/wsl_memory_recheck_24g.log` and `reports/wsl_memory_recheck_24g_report.md`.
- Obsidian note: `05_Issues/Issue_20260530_2100_isaaclab_wsl_memory_below_minimum.md`

## Issue_20260530_2105_go2_config_joint_case_mismatch

- Status: open
- Area: Go2 URDF asset / joint mapping
- Symptom: `GO2_URDF/config/joint_names_go2_description.yaml` contains `Fl_thigh_joint`.
- Trigger: P4 Go2 URDF asset audit.
- Evidence: the URDF defines `FL_thigh_joint`, and all 12 URDF movable joints are otherwise complete.
- Initial judgement: this is a real case-sensitivity risk if the config YAML is consumed downstream.
- Resolution: do not modify the original URDF archive; handle through normalization or explicit mapping in a later port step.
- Verification: `reports/go2_urdf_asset_audit.json` and `reports/go2_leg_order_mapping.json`.
- Obsidian note: `05_Issues/Issue_20260530_2105_go2_config_joint_case_mismatch.md`

## Issue_20260530_2240_isaacsim_eula_import_gate

- Status: resolved_for_import_with_user_accepted_eula
- Area: Isaac Lab / Isaac Sim import gate
- Symptom: importing Isaac Sim / Isaac Lab prompts for NVIDIA Omniverse EULA acceptance in a noninteractive shell.
- Error text: `Unable to bootstrap inner kit kernel: EOF when reading a line` followed by `Do you accept the EULA? (Yes/No):`
- Trigger: `conda run -n allgaits-isaaclab-py311 python scripts/test_isaaclab_import.py`.
- Evidence: Isaac Sim / Isaac Lab package install completed in `allgaits-isaaclab-py311`, but import failed before empty-scene validation.
- Initial judgement: stop after import gate failure. Do not run empty-scene, Go2 USD conversion, RL training, long simulation, or real robot control.
- Resolution: user explicitly accepted the NVIDIA Omniverse / Isaac Sim EULA and allowed temporary command-scoped `OMNI_KIT_ACCEPT_EULA=YES`. The retry did not edit shell profiles.
- Verification: `logs/isaaclab_import_test_eula_accepted.log` and `reports/isaaclab_import_test_eula_accepted.json` record `status=passed`.
- Obsidian note: `05_Issues/Issue_20260530_2240_isaacsim_eula_import_gate.md`

## Issue_20260530_2333_isaaclab_empty_scene_missing_deps

- Status: partially_resolved_for_flatdict_gymnasium
- Area: Isaac Lab engineering port empty-scene headless gate
- Symptom: the official empty-scene script reached Isaac Sim startup but failed on missing Python modules.
- Error text: `ModuleNotFoundError: No module named 'flatdict'`; extension startup also reported `No module named 'gymnasium'`.
- Trigger: `timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless` in `allgaits-isaaclab-py311`.
- Evidence: EULA import gate passed first, Torch Blackwell smoke passed, then the headless log recorded missing dependencies.
- Initial judgement: the current Isaac Lab install is incomplete for headless simulation. Stop here because this round forbids reinstall unless reported first.
- Resolution: P4.1.2 installed `flatdict==4.0.1` and `gymnasium==1.2.1` in `allgaits-isaaclab-py311`; `flatdict` required the approved `setuptools<82` / `--no-build-isolation` fallback.
- Verification: `logs/p4_1_2_dependency_audit_after.log` and `reports/p4_1_2_dependency_repair_report.md` show both imports pass.
- Obsidian note: `05_Issues/Issue_20260530_2333_isaaclab_empty_scene_missing_deps.md`

## Issue_20260531_0015_isaaclab_prettytable_next_dependency

- Status: resolved_for_prettytable
- Area: Isaac Lab engineering port empty-scene headless gate
- Symptom: after repairing `flatdict` and `gymnasium`, empty-scene headless logs the next missing module.
- Error text: `ModuleNotFoundError: No module named 'prettytable'`
- Trigger: `timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless`.
- Evidence: local Isaac Lab `source/isaaclab/setup.py` lists `prettytable==3.3.0`, but `prettytable` was outside the P4.1.2 install allowlist.
- Initial judgement: stop and request another narrow dependency gate before installing `prettytable`.
- Resolution: P4.1.3 installed only the approved `prettytable==3.3.0`; `wcwidth` was already present and was not installed in this round. Import and Torch CUDA gates still pass.
- Verification: `logs/isaaclab_empty_scene_headless_after_dependency_repair.log` and `reports/isaaclab_empty_scene_headless_after_dependency_repair_result.json`.
- Obsidian note: `05_Issues/Issue_20260531_0015_isaaclab_dependency_or_headless_prettytable.md`

P4.1.3 recurrence note: after `prettytable==3.3.0` was installed, the official empty-scene headless command advanced to the next missing dependency, `hid`.

## Issue_20260531_0007_pip_resolver_packaging_side_effect

- Status: open
- Area: Isaac Lab dependency repair / pip resolver
- Symptom: the approved `setuptools<82 wheel` fallback caused pip to change `packaging` to `26.2`.
- Trigger: fallback after `flatdict==4.0.1` failed to build due to missing `pkg_resources`.
- Evidence: `pip check` reports `isaaclab-rl` requires `packaging<24` and `isaacsim-core` requires `packaging==23.0`.
- Initial judgement: do not repair this with an unapproved package operation. Record the conflict and stop if it causes runtime failure.
- Resolution: not resolved in this round.
- Verification: `logs/p4_1_2_dependency_audit_after.log` and `reports/p4_1_2_dependency_repair_report.md`.
- Obsidian note: `05_Issues/Issue_20260531_0007_isaaclab_dependency_or_headless_pip_packaging.md`

P4.1.3 note: `pip check` still reports the `packaging==26.2` conflict plus the existing `psutil==7.2.2` mismatch. Neither was modified in P4.1.3.

## Issue_20260531_0042_isaaclab_hid_next_dependency

- Status: open
- Area: Isaac Lab engineering port empty-scene headless gate
- Symptom: after repairing `prettytable`, empty-scene headless logs the next missing module.
- Error text: `ModuleNotFoundError: No module named 'hid'`
- Trigger: `timeout 120s ./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless`.
- Evidence: Isaac Lab import passed, Torch Blackwell smoke passed, and the P4.1.3 headless log reached Isaac Sim startup before extension import failed on `hid`.
- Initial judgement: stop and request another narrow dependency gate. Do not infer or install the package provider for `hid` without local Isaac Lab setup metadata or official documentation plus user approval.
- Resolution: not resolved in this round.
- Verification: `logs/isaaclab_empty_scene_headless_after_prettytable_repair.log` and `reports/isaaclab_empty_scene_headless_after_prettytable_repair_result.json`.
- Obsidian note: `05_Issues/Issue_20260531_0042_isaaclab_prettytable_or_headless_hid.md`

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun Empty Scene Timeout Issue

- `2026-05-31T02:29:34`: `LONGRUN_P4_1_4_TO_P6_SAFE_AUTOPROGRESS_DEPENDENCY_HEADLESS_GO2_PORT_AND_MICRO_TRAINING_SMOKE` reached empty-scene headless startup but did not close within the bounded window.
- Classification: `empty_scene_headless_timeout_after_startup_needs_manual_review`.
- Go2/P5/P6 were skipped by gate policy.
- Next step: debug why official `create_empty.py --headless` does not exit cleanly after startup, without changing packaging/psutil unless runtime points there.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->

## Issue_20260531_1235_finite_empty_scene_timeout

- Status: open
- Area: Isaac Lab engineering port finite empty-scene shutdown gate
- Symptom: the bounded finite empty-scene script reached AppLauncher and SimulationContext-related output but did not reach the finite setup-complete marker or write JSON before the command window was exceeded.
- Trigger: `timeout 180s ./isaaclab.sh -p scripts/test_isaaclab_empty_scene_finite_shutdown.py --headless --num_steps 20 --dt 0.01`.
- Evidence: `$WORKSPACE_ROOT/logs/isaaclab_finite_empty_scene_shutdown.log` and `$WORKSPACE_ROOT/reports/isaaclab_finite_empty_scene_shutdown_result.json`.
- Initial judgement: official `create_empty.py` timeout remains `clean_start_timeout_candidate`, but finite confirmation failed, so official timeout reinterpretation remains `still_unknown`.
- Resolution: not resolved in this round. Go2 normalization/import and P5 skeleton were skipped.
- Safety: no dependency repair, package install, training, viewer run, USD conversion, real robot control, or strict reproduction claim was made.
- Obsidian note: `05_Issues/Issue_20260531_1235_finite_empty_scene_or_go2_timeout.md`

## Issue_20260531_1324_progressive_empty_scene_reset_timeout

- Status: open
- Area: Isaac Lab engineering port empty-scene reset gate
- Symptom: `app_launcher_only` and `sim_context_only` passed, but `reset_only` timed out after writing `before_reset`.
- Trigger: `timeout 300s ./isaaclab.sh -p scripts/test_isaaclab_progressive_empty_scene_debug.py --headless --mode reset_only`.
- Evidence: `$WORKSPACE_ROOT/reports/empty_scene_debug/reset_only_result.json` and `$WORKSPACE_ROOT/logs/empty_scene_debug/reset_only.log`.
- Notable log evidence: PhysX GPU solver and GPU broadphase pipeline fallback warnings appeared immediately after `before_reset`.
- Classification: `blocked_at_reset`.
- Resolution: not resolved in this round. One-step, twenty-step, Go2 import, P5, P6, and training were skipped.
- Safety: no dependency repair, package install, Go2 import, USD conversion, training, viewer run, real robot control, or strict reproduction claim was made.
- Obsidian note: `05_Issues/Issue_20260531_1324_progressive_empty_scene_reset_timeout.md`
## P4.1.7 Reset Runtime Variant Blocker

- Status: partial blocker.
- Evidence: CUDA/default reset variants stop at `before_reset` with PhysX GPU solver and broadphase fallback warnings; no fatal error or missing dependency marker was found.
- Mitigation tested: `SimulationCfg(device="cpu")` reaches `after_reset`.
- Remaining blocker: one-step CPU confirmation was not run because WSL exec became unavailable after the CPU reset run, and visible WSL client processes belonged to another project and were not terminated.
- Next action: rerun CPU one-step confirmation when WSL exec is available.

## P4.1.8 Shutdown Close Hang

- Status: open.
- Evidence: CPU one-step and twenty-step both reached `after_step`, but both entered `before_close` and did not reach `after_close`.
- Classification: `cpu_steps_passed_shutdown_hang_controlled`.
- Cleanup: external `timeout -k` ended the run; no exact leftover `test_isaaclab_reset_variants.py.*cpu_device_reset` process remained.
- WSL health: `WSL_EXEC_OK` after CPU step tests; prior WSL exec outage did not recur.
- Next action: run a focused shutdown/cleanup gate before Isaac-based Go2 import.

## P4.1.9 Shutdown Policy

- Status: controlled policy available, clean close unresolved.
- Policy: `process_isolated_controlled_termination_required`.
- Evidence: child wrote JSON after CPU reset and 20 steps; close did not return; parent terminated only the child process group; no exact leftover child process remained.
- Go2 normalization: pure file-level normalization passed.
- Next action: Isaac-based Go2 import can be attempted only under parent/child isolation and timeout policy, or after a clean-close fix.
# 2026-05-31 P5/P6 issues

- P6 official training smoke skipped: `rsl_rl`, `rl_games`, and `skrl` missing.
- P6 AllGaits-Go2 reset/step skipped: task not registered.
- P6 AllGaits-Go2 micro-training skipped: task not registered and no validated IK/PD command path.
- Runtime cleanup remains process-isolated controlled termination; clean close unresolved.
- GPU reset path remains unresolved.

## 2026-05-31 P6.1 issues

- Official training smoke skipped: trainer backends `rsl_rl`, `rl_games`, and `skrl` missing.
- AllGaits-Go2 reset/step skipped: no IK/PD action-to-command path.
- AllGaits-Go2 micro-training skipped: no IK/PD action-to-command path.
- P6.2 recommended next gate: IK/PD command path design and validation.

## 2026-05-31 P6.2 issues

- Clean Isaac close remains unresolved; joint target smoke used controlled parent/child termination.
- Trainer backends remain missing but were out of scope and were not installed.
- No new IK/PD blocker remains for offline command-path dry-run.
- Next gate should be P6.3 commanded reset/step, not training.
- Final safety review command issue: one staged grep command was malformed at the shell boundary and invoked the `apt` CLI without sudo; it failed with permission/lock errors, installed nothing, and made no system changes. Mitigation: use base64-wrapped bash scripts for grep patterns containing shell metacharacters.

## 2026-05-31 P6.3 issues

- Clean Isaac close remains unresolved; commanded smokes passed with controlled parent/child termination.
- P6.3 does not validate torque-level PD control, locomotion quality, training, or real robot safety.
- Trainer backends remain out of scope and were not installed.
# P6.4.1 WSL execution unavailable

- date: 2026-06-01
- status: open
- impact: RSL-RL config discovery and trainer-compatible reset/step smoke were skipped.
- evidence: `wsl --exec /bin/echo WSL_OK` timed out; `wsl --shutdown` was not used because unrelated WSL `LegSA-GINS` jobs were alive.
- mitigation: implemented and statically validated source skeleton only; no runtime success was claimed.
- continuation evidence: a follow-up `wsl --exec /bin/echo WSL_OK` probe also timed out. Only stale echo probe clients were terminated; unrelated WSL jobs were not touched.
- blocked audit threshold: a third `wsl --exec /bin/echo WSL_OK` probe timed out on 2026-06-01. The same blocker has now repeated across three consecutive goal turns, so the active goal is blocked until WSL execution recovers or the user approves a separate WSL interruption/recovery action.

## Issue_20260602_1643_megarun_p6_6_p7_p8_wsl_exec_unavailable

- Status: open
- Area: P6.6/P7/P8 closure/evaluation/small training megarun
- Symptom: WSL command execution timed out before the runtime phase.
- Evidence: read-only `wsl bash -lc ...` probes timed out; `wsl echo WSL_EXEC_OK` timed out; PowerShell remained live; `wsl --status` returned status text; `\\wsl.localhost` remained readable.
- Impact: P6.6 evidence package was limited to blocker documentation; P7 checkpoint load/rollout and P8-A/P8-B/P8-C training smokes were skipped.
- Resolution: not resolved in this round.
- Safety: no package install, dependency repair, Isaac runtime, optimizer update, checkpoint creation, video, GPU reset, real robot control, performance claim, convergence claim, gait learning claim, COT claim, paper reproduction claim, or strict reproduction claim occurred.
- Next action: recover WSL execution or approve a separate WSL interruption/recovery action, then rerun the P6.6/P7/P8 gate sequence.
