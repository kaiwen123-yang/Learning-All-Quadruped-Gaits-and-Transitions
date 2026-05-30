# Issues Log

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
