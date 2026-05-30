---
title: MDP Action Observation Reward
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [method, mdp, reward, allgaits]
source: AllGaits Appendix B
status: draft
---

# MDP Action Observation Reward

The action is \(a=[\mu,\omega]\in\mathbb{R}^{8}\). The observation includes velocity commands, base state, joint state, foot contact booleans, last action, and CPG states \(\{r,\dot r,\theta,\dot\theta\}\). The policy is not directly given [[Gait_Coupling_Matrices]] or [[Pattern_Formation]] style parameters.

The reward targets base velocity tracking, undesired base velocity penalties, angular velocity penalties, and power penalty. It does not add explicit gait-style rewards.

This note feeds [[PPO_Training_Setup]] and [[Evaluation_Protocol]].
