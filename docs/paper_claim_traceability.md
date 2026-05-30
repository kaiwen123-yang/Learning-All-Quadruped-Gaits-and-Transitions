# Paper Claim Traceability

Status values: `implemented`, `documented`, `planned`, `not_started`, `needs_user_confirmation`.

| Claim | Paper source | Repo implementation or doc | Status | Notes |
| --- | --- | --- | --- | --- |
| AllGaits learns a single policy for all quadruped gaits and transitions. | Abstract / title | `README.md`, `PLAN.md`, `notes/obsidian/01_Paper/AllGaits_2411_04787v1.md` | documented | Reproduction code currently covers only educational math layer. |
| Framework includes policy, CPG rhythm generation, gait coupling matrix, pattern formation, IK, and joint PD. | Fig. 2 | `docs/paper_reproduction_plan.md`, `docs/paper_pdf_source_alignment.md` | documented | IK/PD are not implemented in minimal reproduction. |
| CPG state includes \(r_i\) and \(\theta_i\). | Eq. 1 / Eq. 2 | `src/allgaits/cpg.py` | implemented | Four-leg oscillator implemented with Euler and RK4. |
| Policy outputs \(\mu_i\) and \(\omega_i\) for each leg. | Method / action space | `docs/paper_reproduction_plan.md`, `docs/isaacgym_feasibility_plan.md` | documented | No policy network yet. |
| Action space is \(a=[\mu,\omega]\in\mathbb{R}^{8}\). | Method / action space | `docs/paper_reproduction_plan.md`, `docs/isaacgym_feasibility_plan.md` | documented | Strict route must preserve this interface. |
| `LEG_ORDER = [FR, FL, HR, HL]`. | Fig. 3 caption / phase matrix text | `src/allgaits/gaits.py`, `docs/leg_order_and_phase_convention.md` | implemented | Tests enforce this order. |
| Fig. 3 is the contact timing figure. | Fig. 3 caption | `docs/figure3_timing_audit.md`, `notes/obsidian/01_Paper/Paper_Figures_Index.md` | implemented | P1.1 corrected prior wording. |
| Amble timing is `[[0.5, 0.0], [0.3, 0.8]]`, mapping to `[0.5, 0.0, 0.3, 0.8]`. | Fig. 3 | `src/allgaits/gaits.py`, `tests/test_paper_figure3_values.py` | implemented | P1.1 fixed the previous mismatch. |
| Eq. 2 coupling sign is consistent with \(\phi_{ij}=2\pi(p_j-p_i)\). | Eq. 2 | `src/allgaits/cpg.py`, `tests/test_phase_convention.py` | implemented | Sanity test checks local stabilizing sign. |
| Pattern formation uses \(x_{i,\mathrm{foot}}\) and \(z_{i,\mathrm{foot}}\). | Eq. 3 / Eq. 4 | `src/allgaits/pattern_formation.py` | implemented | No Go1 IK yet. |
| Pattern parameters include \(h\), \(x_{\mathrm{off}}\), \(g_c\), \(g_p\), and \(d_{\mathrm{step}}\). | Eq. 3 / Eq. 4 / training details | `src/allgaits/pattern_formation.py`, `docs/paper_reproduction_plan.md` | implemented | Training sampling ranges are documented but not simulated. |
| \(h\), \(x_{\mathrm{off}}\), \(g_c\), \(g_p\) are sampled during training. | Pattern formation / training details | `docs/paper_reproduction_plan.md`, `docs/isaacgym_feasibility_plan.md` | documented | Training ranges: \(h\in[0.18,0.35]\), \(x_{\mathrm{off}}\in[-0.08,0.03]\), \(g_c\in[0.02,0.12]\), \(g_p\in[0,0.015]\). |
| Table I reward terms define the PPO reward. | Table I | `docs/paper_claim_traceability.md` | planned | Reward implementation not started. |
| Table II randomized parameters define domain randomization. | Table II | `docs/paper_pdf_source_alignment.md`, `docs/isaacgym_feasibility_plan.md` | planned | Simulator not installed. |
| Training stack is Isaac Gym + PhysX + Unitree Go1 + PPO. | Training details | `docs/isaacgym_feasibility_plan.md` | planned | Waiting user approval. |
| Paper uses 4096 parallel Go1 robots on RTX 3090. | Training details | `docs/isaacgym_rtx5080_wsl22_risk.md` | documented | Current machine must not start at 4096 envs. |
| Policy runs at 100 Hz; torques/oscillator integration run at 1 kHz. | Training/control details | `docs/paper_reproduction_plan.md` | documented | Minimal CPG uses default `dt=0.001`. |
| Velocity command changes every 5 s; gait coupling matrix changes every 3 s. | Training details | `docs/paper_claim_traceability.md` | planned | Not implemented in minimal reproduction. |
| Fig. 4 is COT parameter experiment. | Fig. 4 | `notes/obsidian/01_Paper/Paper_Figures_Index.md` | documented | Evaluation figure anchor documented. |
| Fig. 5 is most optimal COT for all gaits. | Fig. 5 | `docs/paper_pdf_source_alignment.md` | documented | No evaluation code yet. |
| Fig. 6 reports mean oscillator amplitudes and frequencies. | Fig. 6 | `docs/paper_pdf_source_alignment.md` | documented | Future evaluation target. |
| Fig. 7 reports angular velocity and joint acceleration residuals. | Fig. 7 | `docs/paper_pdf_source_alignment.md` | documented | Future evaluation target. |
| Novel gaits and leg failure robustness are later goals. | Later experiments | `PLAN.md` | planned | P7 extension, not current stage. |

## Traceability Gaps

- Direct local PDF text extraction uses only standard-library checks; visual extraction of exact Table I/Table II numeric values still needs a better parser or manual review.
- Reward, domain randomization, PPO training, Go1 IK, and simulator integration are not implemented.
