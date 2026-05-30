---
title: Gait Coupling Matrices
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, gait, coupling, allgaits]
source: AllGaits Fig. 3 contact timing audit
status: implemented-minimal
---

# Gait Coupling Matrices

Leg order is fixed as FR, FL, HR, HL. Fig. 3 provides normalized contact timings for Walk, Amble, Trot, Pace, Bound, Pronk, Canter, Transverse Gallop, and Rotary Gallop.

P1.1 mapping convention:

```text
Fig. 3 visual 2x2 layout = [[FR, FL], [HR, HL]]
phase vector = [FR, FL, HR, HL]
```

`src/allgaits/gaits.py` converts timings \(p_i\in[0,1)\) to phase bias:

$$
\phi_{ij}=2\pi(p_j-p_i)
$$

The matrix is used by [[CPG_Rhythm_Generation]]. In Eq. 2, \(\sin(\theta_j-\theta_i-\phi_{ij})\) is zero when \(\theta_j-\theta_i=\phi_{ij}\), so this definition is consistent with the coupling sign. Strong coupling \(w_{ij}=10\) is used in the paper.

Generated JSON is written to `$WORKSPACE_ROOT/results/gait_phase_matrices.json`. Audit output is written by `scripts/audit_gait_matrices.py` to `$WORKSPACE_ROOT/reports/figure3_timing_audit_report.md`.
