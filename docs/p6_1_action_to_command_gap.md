# P6.1 Action-to-Command Gap

## 2026-05-31 P6.1 status

- action interface: `a=[mu, omega] in R^8`
- CPG dry-run: available
- 2D foot trajectory dry-run: available
- Go2 3D leg-frame transform: not implemented
- IK solver: not implemented
- runtime PD/action term: not implemented
- safe action-to-joint-position conversion: not implemented
- `no_ik_pd_command_path`: true

AllGaits-Go2 reset/step with policy actions and AllGaits-Go2 micro-training are
blocked until this command path is designed and validated.

## 2026-05-31 P6.2 update

- Go2 3D URDF FK: implemented offline.
- Numeric DLS IK: implemented offline.
- CPG pattern delta to joint target dry-run: passed for all 9 gaits.
- Joint limit / reorder / command safety validation: passed.
- Isaac neutral joint target smoke: passed under CPU-only parent/child isolation.

`no_ik_pd_command_path` is now `partially_resolved`: the offline command path
and neutral joint target smoke exist, but a commanded AllGaits reset/step gate
and torque-level controller validation remain future work.

## 2026-05-31 P6.3 update

The action-to-command gap is now sufficient for bounded Isaac Lab joint-position
target smokes: neutral hold, tiny perturbation, single `trot` command snapshot,
and all-9-gait one-step snapshots passed. Torque-level PD control remains
unvalidated.
## P6.4 Follow-On

P6.4 closes the reset/step smoke gap for a bounded engineering-port skeleton by adding `AllGaits-Go2-RL-Smoke-v0`, static observation/reward/termination specs, and a CPU parent/child reset-step smoke. It does not close the trainer-compatible Isaac Lab environment gap; micro-training remains skipped until a real trainer-compatible task exists.
