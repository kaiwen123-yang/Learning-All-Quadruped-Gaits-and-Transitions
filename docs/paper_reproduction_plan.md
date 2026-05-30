# Paper Reproduction Plan

## Scope

The target paper is "AllGaits: Learning All Quadruped Gaits and Transitions" by Bellegarda, Shafiee, and Ijspeert. The OpenReview page lists the work as RoboLetics 2.0 ICRA 2025 Oral with CC BY 4.0 metadata and states the TL;DR as a single policy for all quadruped gaits and transitions: <https://openreview.net/forum?id=i3hPyjG4lC>.

## Paper Facts To Preserve

- Goal: learn one policy that can produce all quadruped gaits and transitions.
- Architecture: DRL policy, CPG rhythm generation, gait coupling matrix, pattern formation, IK, joint PD.
- Leg order: `FR, FL, HR, HL`.
- Policy action: \(a=[\mu,\omega]\in\mathbb{R}^{8}\), with \(\mu_i\) and \(\omega_i\) for each leg.
- Policy rate: 100 Hz.
- CPG, pattern formation, IK, and torque update rate: 1 kHz.
- Simulator: Isaac Gym + PhysX.
- Robot: Unitree Go1.
- RL algorithm: PPO.
- Training scale: 4096 Go1 robots on a single RTX 3090 in the paper.
- Training includes flat terrain, domain randomization, and push disturbances.
- Evaluation includes COT, base angular velocity, joint acceleration, gait-style sweep, and speed-dependent best gait.
- The paper reports walk as most energy-efficient at 0.3-0.9 m/s and pace as lowest COT at 0.9-3.0 m/s, while other metrics can change the optimal gait.

Paper text references:

- Abstract and architecture summary: OpenReview PDF page 0, lines 2-22.
- Method and control-rate summary: PDF page 0-1, lines 67-113.
- CPG and pattern formation equations: Appendix A, PDF page 2, lines 320-370.
- Contact timing matrix and leg order: Fig. 3 contact timing. Local PDF visual verification is pending because the required PDF path was missing during P1.1.
- Action/observation/reward/training details: PDF page 3, lines 455-523.
- COT sweep: PDF page 3-4, lines 524-533 and 698-704.

## Equations

Rhythm generation:

$$
\ddot r_i = a\left(\frac{a}{4}(\mu_i-r_i)-\dot r_i\right)
$$

$$
\dot\theta_i = \omega_i + \sum_j r_j w_{ij}\sin(\theta_j-\theta_i-\phi_{ij})
$$

Pattern formation:

$$
x_{i,\mathrm{foot}} = x_{\mathrm{off}} - d_{\mathrm{step}}(r_i-1)\cos(\theta_i)
$$

$$
z_{i,\mathrm{foot}} =
\begin{cases}
-h + g_c\sin(\theta_i), & \sin(\theta_i)>0 \\
-h + g_p\sin(\theta_i), & \mathrm{otherwise}
\end{cases}
$$

Pattern-formation training ranges recorded for strict traceability:

- \(h\in[0.18,0.35]\)
- \(x_{\mathrm{off}}\in[-0.08,0.03]\)
- \(g_c\in[0.02,0.12]\)
- \(g_p\in[0,0.015]\)

Cost of Transport:

$$
\mathrm{COT}=\frac{|P|}{m g v}
$$

## Phase Plan

1. P0/P1/P2: complete educational minimal math reproduction, path discipline, docs, Obsidian, and smoke tests.
2. P3: request approval before installing a Python 3.8 conda environment and Isaac Gym Preview 4.
3. P3 gate: run import/headless/minimal sample tests, then 128/256/512 env smoke tests.
4. P6 gate: scale only after small-env stability; do not assume 4096 envs will fit current WSL memory.
5. P4 fallback: use Isaac Lab only if strict Isaac Gym fails or the user chooses the engineering port.

## First-Stage Limitation

The first-stage code does not implement IK, Go1 assets, PPO, domain randomization, reward training, or sim-to-real. It validates only the CPG/gait/pattern math layer and output-path discipline.
