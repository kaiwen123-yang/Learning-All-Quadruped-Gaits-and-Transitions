---
title: Figure3 Timing Audit
created: 2026-05-30T16:50:00+08:00
updated: 2026-05-30T16:50:00+08:00
tags: [reproduction-log, allgaits, figure3, gait-timing]
source: docs/figure3_timing_audit.md
status: active
---

# Figure3 Timing Audit

P1.1 audited Fig. 3 contact timing against code and generated phase matrices.

Key convention:

```text
Fig. 3 visual 2x2 = [[FR, FL], [HR, HL]]
LEG_ORDER = [FR, FL, HR, HL]
```

Phase matrix:

$$
\phi_{ij}=2\pi(p_j-p_i)
$$

This convention is consistent with [[CPG_Rhythm_Generation]] because Eq. 2 uses \(\sin(\theta_j-\theta_i-\phi_{ij})\), which is zero at the target relative phase.

Found and fixed:

- [[Issue_20260530_1650_fig3_timing_mapping]]

Related:

- [[Gait_Coupling_Matrices]]
- [[AllGaits_2411_04787v1]]
- [[Minimal_CPG_Reproduction_Log]]
