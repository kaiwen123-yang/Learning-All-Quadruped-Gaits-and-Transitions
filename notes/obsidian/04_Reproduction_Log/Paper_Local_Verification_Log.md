---
title: Paper Local Verification Log
created: 2026-05-30T17:40:00+08:00
updated: 2026-05-30T17:40:00+08:00
tags: [paper, verification, allgaits]
source: docs/paper_pdf_source_alignment.md
status: active
---

# Paper Local Verification Log

Local PDF anchors confirmed for [[AllGaits_2411_04787v1]]:

- Fig. 2 architecture: policy, [[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], [[Pattern_Formation]], IK, joint PD.
- Eq. 1/Eq. 2 CPG.
- Fig. 3 contact timing.
- Eq. 3/Eq. 4 [[Pattern_Formation]].
- Table I reward terms for [[MDP_Action_Observation_Reward]].
- Table II domain randomization.
- Training: Isaac Gym + PhysX + Unitree Go1 + [[PPO_Training_Setup]].
- Evaluation: [[Cost_of_Transport_COT]] and [[Evaluation_Protocol]].

Unresolved: current parser is lightweight; visual review remains useful before strict reproduction.
