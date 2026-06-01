# P6.4 AllGaits-Go2 RL Task Skeleton

Status: `done_static_and_runtime_smoke`.

P6.4 adds a separate smoke task namespace:

- Task name: `AllGaits-Go2-RL-Smoke-v0`.
- Action: `a=[mu, omega] in R^8`.
- Default gait for runtime smoke: `trot`.
- Runtime command type: bounded joint position target.

The skeleton is intentionally not a trainer-compatible Isaac Lab `DirectRLEnv` registration. Normal imports do not start Isaac, do not call `gym.make`, and do not require trainer backend packages.

Implemented modules:

- `rl_env_spec.py`
- `rl_task_config.py`
- `rl_action_adapter.py`
- `rl_observation.py`
- `rl_reward.py`
- `rl_termination.py`
- `rl_runtime_boundary.py`
- `rl_registration.py`

Observation spec:

- `q`: 12
- `dq`: 12
- `last_action`: 8
- `cpg_r`: 4
- `cpg_r_dot`: 4
- `cpg_theta`: 4
- `command_velocity_placeholder`: 3
- `gait_id`: 1

Total observation dimension: `48`.

The action adapter reuses the P6.3 command path:

`a=[mu, omega] -> CPG -> pattern formation -> IK -> q_des -> bounded q_cmd`.

Runtime cap:

- Max joint delta: `0.03 rad`.
- Required raw movable joint reorder: `[3, 4, 5, 0, 1, 2, 9, 10, 11, 6, 7, 8]`.

Static smoke result: `passed`.
# P6.4.1 Addendum

`AllGaits-Go2-RL-Smoke-v0` now has a trainer-compatible source skeleton under `src/allgaits/isaaclab_port/trainer_env/`. The P6.4 static/runtime skeleton remains Isaac-free for normal imports. The trainer env runtime modules import Isaac only when loaded by the Isaac Lab runtime path.
