# P5 AllGaits-Go2 CPG Adapter Dry-Run

## 2026-05-31 result

- status: passed
- script: `scripts/test_allgaits_go2_cpg_adapter_dryrun.py`
- report: `reports/p5_p6/allgaits_go2_cpg_adapter_dryrun.md`
- JSON: `reports/p5_p6/allgaits_go2_cpg_adapter_dryrun.json`
- Isaac Lab import: false
- training: false
- control action sent: false

The dry-run validates all nine gait templates, phase-bias matrix shape,
`a=[mu, omega] in R^8` action splitting, CPG stepping, pattern formation output
shape, leg mapping, and Go2 joint-order mapping.

This is not an Isaac Lab environment reset/step and not a training result.
