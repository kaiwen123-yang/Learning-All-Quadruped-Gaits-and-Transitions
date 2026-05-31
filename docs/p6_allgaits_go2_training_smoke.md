# p6 allgaits go2 training smoke

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

P6.0 was not attempted because empty-scene headless did not pass and P5 did not create a registered task.

Read-only planning found official training entrypoints under Isaac Lab, including `rsl_rl/train.py`, `rl_games/train.py`, and `skrl/train.py`, with Cartpole task candidates.

Current blocker for official training stack smoke: backend packages such as `rsl_rl`, `rl_games`, or `skrl` are not installed. No trainer package was installed in this run.

AllGaits-Go2 simulated micro-training remains `skipped_task_not_registered`.

Required boundaries: no paper result claim, no convergence claim, no locomotion quality claim, no real robot deployment claim.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
# 2026-05-31 P5/P6 update

AllGaits-Go2 simulated micro-training was skipped. Required gates did not pass:
official trainer backends are missing, the AllGaits-Go2 task is not registered,
and the adapter has no validated command path. No checkpoint was created.
