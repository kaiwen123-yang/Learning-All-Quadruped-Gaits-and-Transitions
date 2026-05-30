# PLAN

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

## P4 Isaac Lab Engineering Port

- Goal: create a fallback implementation in Isaac Lab if strict Isaac Gym fails.
- Input: Isaac Lab, Unitree Go1/Go2 or compatible quadruped assets, AllGaits CPG interface.
- Output: engineering port plan and minimal locomotion task.
- Acceptance: explicitly documented as a port, not a strict reproduction.
- Current status: not_started.
- Risks: results may not match the paper because simulator, APIs, and assets differ.
- Next step: enter only after P3 feasibility fails or user chooses the port.

## P5 Small-Scale Simulation Smoke Test

- Goal: run the smallest possible simulation validation before training.
- Input: strict or port environment, pretrained or random policy smoke setup.
- Output: logs, screenshots/videos if needed, issue records.
- Acceptance: no formal training, only import/headless/small rollout.
- Current status: not_started.
- Risks: WSL graphics/headless/Vulkan/CUDA mismatch.
- Next step: define exact smoke command after environment choice.

## P6 Main Paper Experiment Reproduction

- Goal: reproduce main AllGaits training and evaluation.
- Input: validated simulator, PPO, reward, randomization, gait/style sweeps.
- Output: COT, angular velocity, joint acceleration, gait-style sweep results.
- Acceptance: documented deviations, seeds, hardware limits, and all outputs stored in `WORKSPACE_ROOT`.
- Current status: not_started.
- Risks: 4096-env training may exceed memory/GPU compatibility limits.
- Next step: scale from 512 to 1024/2048/4096 only after smoke success.

## P7 Extensions

- Goal: reproduce or extend novel gaits, leg failure robustness, and Go1/Go2 transfer.
- Input: trained policy and stable simulator/deployment path.
- Output: extension reports, videos, issue notes.
- Acceptance: clearly separated from first-stage and strict main reproduction.
- Current status: not_started.
- Risks: hardware deployment and safety constraints.
- Next step: defer until P6 is stable.
