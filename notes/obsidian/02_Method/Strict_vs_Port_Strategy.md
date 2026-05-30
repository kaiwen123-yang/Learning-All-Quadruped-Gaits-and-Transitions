---
title: Strict vs Port Strategy
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [strategy, strict-reproduction, isaac-gym, isaac-lab]
source: docs/strict_vs_port_strategy.md
status: active
---

# Strict vs Port Strategy

Strict route: Isaac Gym + PhysX + Unitree Go1 + PPO. It depends on [[IsaacGym_Legacy_Risk]] and a separate [[Conda_Environment_Strategy]].

Port route: Isaac Lab only as fallback. It must preserve [[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], [[Pattern_Formation]], [[MDP_Action_Observation_Reward]], and [[Evaluation_Protocol]], but it is not a strict reproduction. See [[IsaacLab_Port_Risk]].

Active route: educational minimal reproduction.
