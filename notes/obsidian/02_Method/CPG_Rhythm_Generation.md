---
title: CPG Rhythm Generation
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, cpg, allgaits]
source: AllGaits Appendix A
status: implemented-minimal
---

# CPG Rhythm Generation

The oscillator state for each leg contains \(r_i\) and \(\theta_i\). The policy outputs \(\mu_i\) and \(\omega_i\), linked to [[MDP_Action_Observation_Reward]].

$$
\ddot r_i = a\left(\frac{a}{4}(\mu_i-r_i)-\dot r_i\right)
$$

$$
\dot\theta_i = \omega_i + \sum_j r_j w_{ij}\sin(\theta_j-\theta_i-\phi_{ij})
$$

For first-stage code, `src/allgaits/cpg.py` implements Euler and RK4 integration with default \(dt=0.001\) and \(w_{ij}=10\). It consumes \(\Phi\) from [[Gait_Coupling_Matrices]] and feeds [[Pattern_Formation]].
