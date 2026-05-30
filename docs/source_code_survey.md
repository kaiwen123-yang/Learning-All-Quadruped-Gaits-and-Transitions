# Source Code Survey

Generated: 2026-05-30

This is a read-only survey. No third-party source code has been copied into this repository.

## AllGaits Official Code

I found the OpenReview paper page and PDF, but did not find an official AllGaits code repository in the first survey pass. The OpenReview page links the PDF, authors, venue metadata, and CC BY 4.0 paper license metadata, but no code link is visible in the page text: <https://openreview.net/forum?id=i3hPyjG4lC>.

Decision: do not assume official code exists. Continue with educational minimal reproduction and record any later official code discovery before using it.

## CPG-RL

The AllGaits paper explicitly uses CPG-RL as the basis for the rhythm-generation layer. Search results expose the CPG-RL paper but not an obvious official code repository. CatalyzeX reports "Request Code", so there is no confirmed official public code link from that page: <https://www.catalyzex.com/paper/cpg-rl-learning-central-pattern-generators>.

Decision: use the equations from the AllGaits paper and CPG-RL conceptually; do not copy CPG-RL code.

## DeepTransition

`MiladShafiee/DeepTransition` is a public implementation related to CPG-RL and gait transitions. GitHub search result metadata reports MIT license and a repository containing `legged_gym` and `rsl_rl` folders: <https://github.com/MiladShafiee/DeepTransition>.

Decision: useful reference for interface and project structure only. Do not vendor code in P0/P2.

## legged_gym

`leggedrobotics/legged_gym` provides Isaac Gym environments for legged robots, including sim-to-real components, domain randomization, noisy observations, and random pushes. Its README recommends Python 3.8, PyTorch 1.10 CUDA 11.3, and Isaac Gym Preview 3 for that repo. It also says the environments have migrated to Isaac Lab and this repo will receive limited support: <https://github.com/leggedrobotics/legged_gym>.

Decision: relevant for strict Isaac Gym-style architecture, but old dependency targets are a compatibility risk.

## IsaacGymEnvs

`isaac-sim/IsaacGymEnvs` is the NVIDIA Isaac Gym benchmark environment repository. The repo page states it was archived on 2026-04-14 and is read-only. The README recommends Isaac Gym Preview 4 and a conda environment, and exposes vectorized env creation, headless mode, domain randomization, and checkpoint conventions: <https://github.com/isaac-sim/IsaacGymEnvs>.

Decision: relevant strict reproduction reference, but archive status increases maintenance risk.

## Isaac Lab

`isaac-sim/IsaacLab` is the current Isaac Sim-based robot-learning framework. The README describes a GPU-accelerated open-source framework for RL, imitation learning, and motion planning, with robot and environment libraries and Isaac Sim version dependencies: <https://github.com/isaac-sim/IsaacLab>.

Decision: viable engineering port candidate, not a strict AllGaits reproduction target.

## Unitree Go1/Go2 RL Environments

`unitreerobotics/unitree_rl_gym` supports Unitree Go2, H1, H1_2, and G1, with Isaac Gym, Mujoco, and physical deployment workflow. The repository states BSD 3-Clause licensing: <https://github.com/unitreerobotics/unitree_rl_gym>.

The current first survey did not confirm direct Go1 support in this repo. The AllGaits paper uses Unitree Go1, so strict reproduction still needs Go1 assets/environment validation.

Decision: useful for Unitree RL patterns and Go2/G1 migration, not direct proof of Go1 strict compatibility.

## License/Use Decision

- Do not copy third-party code during bootstrap.
- If a reference implementation is needed later, prefer submodule or explicit dependency with license review.
- Keep this repository's first-stage code independently implemented from equations and project requirements.

## P1.2 Longtask Update

No official public AllGaits code was found in OpenReview/CatalyzeX/GitHub-visible survey. Useful references are:

| Target | URL | License / Terms | Strict route | Port route | Decision |
| --- | --- | --- | --- | --- | --- |
| AllGaits official code | <https://openreview.net/forum?id=i3hPyjG4lC> | Paper CC BY 4.0; no code license found | No public official repo found | Paper is primary spec | No submodule. |
| CPG-RL | <https://arxiv.org/abs/2211.00458> | No official code license found | Conceptual predecessor | CPG interface reference | Read paper only. |
| DeepTransition | <https://github.com/MiladShafiee/DeepTransition> | MIT plus redistributed code licenses | Useful author-overlap reference | Useful CPG/RL reference | Read-only first; submodule only after license/size audit. |
| legged_gym | <https://github.com/leggedrobotics/legged_gym> | BSD-3-Clause; asset licenses separate | Legacy Isaac Gym legged RL reference | Superseded by Isaac Lab | Possible pinned reference after approval. |
| IsaacGymEnvs | <https://github.com/isaac-sim/IsaacGymEnvs> | BSD-3-Clause; archived/read-only | Preview 4 API/sample reference | Less relevant | Reference only. |
| Isaac Lab | <https://github.com/isaac-sim/IsaacLab> | BSD-3-Clause / Apache-2.0 components; Isaac Sim terms | Not strict | Strong fallback route | Do not install until port approved. |
| Unitree RL Gym | <https://github.com/unitreerobotics/unitree_rl_gym> | BSD-3-Clause | Useful modern Unitree Isaac Gym reference, not Go1 strict | Useful extension reference | Read-only first. |
| Unitree RL Lab | <https://github.com/unitreerobotics/unitree_rl_lab> | Apache-2.0 | Not strict | Useful Isaac Lab Unitree reference | Port-only. |
| walk-these-ways | <https://github.com/Improbable-AI/walk-these-ways> | MIT plus legged_gym/rsl_rl licenses | Strong Go1 + Isaac Gym Preview 4 reference, not AllGaits | Go1 deployment reference | Read-only first; repo contains runs/pretrained-like content. |

Risk: source requirements are README-derived and may be stale for RTX 5080 + WSL2 Ubuntu 22.04.
