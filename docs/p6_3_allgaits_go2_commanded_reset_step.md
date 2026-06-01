# P6.3 AllGaits-Go2 Commanded Reset Step

P6.3 uses the P6.2 offline command path to issue bounded Isaac Lab joint-position targets for Go2 under CPU-only parent/child isolation.

Result: `passed_all_9_gait_snapshots`.

Stages:

- `neutral_hold`: passed controlled termination, 5 steps.
- `tiny_perturbation`: passed controlled termination, max delta `0.005 rad`, 5 steps.
- `commanded_single_gait`: passed controlled termination, selected gait `trot`, max delta `0.02997 rad`, 20 steps.
- `commanded_all_gaits_snapshot`: passed controlled termination, 9/9 gait snapshots, one step per gait, max delta `0.02997 rad`.

This is a commanded reset/step smoke only. It is not training, not a gait cycle, not a performance result, not strict reproduction, and not real-robot safety evidence.
## P6.4 Follow-On

P6.4 reuses the P6.3 bounded command path for the RL smoke skeleton. The selected single gait remains `trot`, the fixed action remains `[1.2, 1.2, 1.2, 1.2, 2.0, 2.0, 2.0, 2.0]`, and the runtime joint delta cap remains `0.03 rad`.

P6.4 adds finite observation/reward/termination checks around the same parent/child CPU reset/step policy. This does not convert P6.3 into training and does not add any locomotion, convergence, COT, or paper-result claim.
# P6.4.1 Follow-On

P6.4.1 reuses the P6.3 bounded command path in a DirectRLEnv source skeleton. The action remains `a=[mu, omega] in R^8`, the selected smoke gait remains `trot`, and the runtime delta limit remains `0.03 rad`.
