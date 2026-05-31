# P6.1 Action-to-Command Gap

## 2026-05-31 status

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
