# Paper PDF Source Alignment

## Local Source

- Original user-provided PDF: `$WORKSPACE_ROOT/2411.04787v1.pdf`
- Archived project PDF: `$WORKSPACE_ROOT/papers/2411.04787v1.pdf`
- Archive method: non-overwriting copy equivalent to `cp -n`.
- Git policy: PDF files are ignored and must not be committed.

## Verification

- Size: `2,150,285 bytes`
- SHA256: `3dffecb5fcdf572b86c517c1729201142a6c29ec343eecef5fc3a08fec9ae13e`
- Page count estimate: `7`
- Page count method: Python standard-library regex over `/Type /Page` entries.
- `pdfinfo`: not available in current WSL audit shell.
- Python PDF libraries: not installed in current audit Python.

Run:

```bash
python3 scripts/verify_paper_source.py
```

Outputs:

- `$WORKSPACE_ROOT/reports/paper_source_verification.json`
- `$WORKSPACE_ROOT/logs/paper_source_verification.log`

## Local PDF Facts Confirmed

The local PDF was sufficient to confirm these anchors without installing dependencies:

- Fig. 2 is the control architecture.
- Eq. 1 and Eq. 2 are the CPG rhythm generation equations.
- Fig. 3 is the contact timing figure.
- Eq. 3 and Eq. 4 are pattern formation equations.
- Table I lists reward terms.
- Table II lists randomized parameters.
- Training uses Isaac Gym + PhysX, Unitree Go1, PPO, and 4096 parallel Go1 instances on RTX 3090 in the paper.
- Fig. 4 is the COT parameter experiment.
- Fig. 5 is most optimal COT for all gaits.
- Fig. 6 reports mean oscillator amplitudes and frequencies.
- Fig. 7 reports mean angular velocity and joint acceleration residuals.

## Remaining Limits

The current local extraction did not install `pdftotext`, `pdfinfo`, `pypdf`, `PyPDF2`, `fitz`, `pdfminer`, or `pdfplumber`. It is enough for traceability anchors, but manual visual review is still required before strict reproduction claims.
