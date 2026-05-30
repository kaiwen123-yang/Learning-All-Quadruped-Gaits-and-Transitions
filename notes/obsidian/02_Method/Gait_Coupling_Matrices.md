---
title: Gait Coupling Matrices
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, gait, coupling, allgaits]
source: AllGaits Fig. 4
status: implemented-minimal
---

# Gait Coupling Matrices

Leg order is fixed as FR, FL, HR, HL. Fig. 4 provides normalized contact timings for Walk, Amble, Trot, Pace, Bound, Pronk, Canter, Transverse Gallop, and Rotary Gallop.

`src/allgaits/gaits.py` converts timings \(p_i\in[0,1)\) to phase bias:

$$
\phi_{ij}=2\pi(p_j-p_i)
$$

The matrix is used by [[CPG_Rhythm_Generation]]. Strong coupling \(w_{ij}=10\) is used in the paper.

Generated JSON is written to `$WORKSPACE_ROOT/results/gait_phase_matrices.json`.
