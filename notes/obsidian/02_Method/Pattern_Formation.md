---
title: Pattern Formation
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, pattern-formation, allgaits]
source: AllGaits Appendix A
status: implemented-minimal
---

# Pattern Formation

Pattern formation maps [[CPG_Rhythm_Generation]] states to desired foot positions before IK.

$$
x_{i,\mathrm{foot}}=x_{\mathrm{off}}-d_{\mathrm{step}}(r_i-1)\cos(\theta_i)
$$

$$
z_{i,\mathrm{foot}}=
\begin{cases}
-h+g_c\sin(\theta_i), & \sin(\theta_i)>0 \\
-h+g_p\sin(\theta_i), & \mathrm{otherwise}
\end{cases}
$$

The first-stage implementation outputs foot trajectories only. It does not implement Unitree Go1 IK or PD control.
