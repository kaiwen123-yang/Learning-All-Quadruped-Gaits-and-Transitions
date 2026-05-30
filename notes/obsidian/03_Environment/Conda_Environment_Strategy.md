---
title: Conda Environment Strategy
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [environment, conda, allgaits]
source: environment_audit
status: deferred
---

# Conda Environment Strategy

P0 does not install anything. For strict Isaac Gym reproduction, create a separate Python 3.8 conda environment only after user approval. Keep the audit Python separate from strict simulator dependencies.

Related: [[IsaacGym_Legacy_Risk]], [[Strict_vs_Port_Strategy]], [[PPO_Training_Setup]].
