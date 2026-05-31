# P6.3 AllGaits-Go2 Commanded Reset Step

P6.3 uses the P6.2 offline command path to issue bounded Isaac Lab joint-position targets for Go2 under CPU-only parent/child isolation.

Result: `passed_all_9_gait_snapshots`.

Stages:

- `neutral_hold`: passed controlled termination, 5 steps.
- `tiny_perturbation`: passed controlled termination, max delta `0.005 rad`, 5 steps.
- `commanded_single_gait`: passed controlled termination, selected gait `trot`, max delta `0.02997 rad`, 20 steps.
- `commanded_all_gaits_snapshot`: passed controlled termination, 9/9 gait snapshots, one step per gait, max delta `0.02997 rad`.

This is a commanded reset/step smoke only. It is not training, not a gait cycle, not a performance result, not strict reproduction, and not real-robot safety evidence.
