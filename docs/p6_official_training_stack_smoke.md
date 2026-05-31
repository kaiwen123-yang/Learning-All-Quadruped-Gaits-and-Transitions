# p6 official training stack smoke

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:START -->

## Longrun P4.1.4 To P6 Update

P6.0 was not attempted because empty-scene headless did not pass and P5 did not create a registered task.

Read-only planning found official training entrypoints under Isaac Lab, including `rsl_rl/train.py`, `rl_games/train.py`, and `skrl/train.py`, with Cartpole task candidates.

Current blocker for official training stack smoke: backend packages such as `rsl_rl`, `rl_games`, or `skrl` are not installed. No trainer package was installed in this run.

AllGaits-Go2 simulated micro-training remains `skipped_task_not_registered`.

Required boundaries: no paper result claim, no convergence claim, no locomotion quality claim, no real robot deployment claim.

<!-- LONGRUN_P4_1_4_TO_P6_UPDATE:END -->
# 2026-05-31 P5/P6 update

The official Isaac Lab training smoke was not launched. Preflight found local
training scripts, but `rsl_rl`, `rl_games`, and `skrl` were missing in
`allgaits-isaaclab-py311`, and `pip check` still reports dependency conflicts.
