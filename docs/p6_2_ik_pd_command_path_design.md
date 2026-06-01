# P6.2 IK/PD Command Path Design

Status: `done_offline_and_joint_target_smoke_passed`

P6.2 adds an Isaac Lab + Go2 engineering-port command path:

`a=[mu, omega] -> CPG -> pattern formation delta -> Go2 foot target -> DLS IK -> q_des -> safety gate -> PD metadata`

This is not strict paper reproduction. It does not run RL training, official
training stack smoke, AllGaits-Go2 micro-training, policy evaluation, or real
robot control.

Implementation:

- `src/allgaits/isaaclab_port/kinematics.py`: URDF-driven FK.
- `src/allgaits/isaaclab_port/ik_solver.py`: damped least-squares numeric IK.
- `src/allgaits/isaaclab_port/safety_limits.py`: conservative joint and foot delta gates.
- `src/allgaits/isaaclab_port/action_to_joint_targets.py`: CPG/pattern to joint targets.
- `src/allgaits/isaaclab_port/pd_command.py`: metadata-only PD formula.
- `src/allgaits/isaaclab_port/command_path.py`: offline dry-run orchestration.

Validation:

- Go2 kinematic chain audit: `passed`.
- FK/IK round-trip unit tests: `passed`.
- CPG-to-IK dry-run: `9/9 gaits passed`.
- Isaac Lab joint target API audit: `api_found=true`.
- Go2 joint target smoke: `go2_joint_target_smoke_passed_controlled_termination`.

Boundary:

- `no_ik_pd_command_path` is now `partially_resolved`: an offline IK/PD command
  path and a neutral Isaac joint-position target smoke exist.
- A commanded AllGaits reset/step gate is still separate P6.3 work.
- Torque-level PD control is not validated as a locomotion controller.

## P6.3 Follow-up

P6.3 used this offline command path for bounded Isaac Lab joint-position target
smokes. Runtime commands were blended to `max_delta <= 0.03 rad`; no torque-level
PD controller was claimed.
## P6.4 Follow-On

P6.4 uses the P6.2/P6.3 command path as the action adapter for `AllGaits-Go2-RL-Smoke-v0`:

`a=[mu, omega] -> CPG -> pattern formation -> IK -> q_des -> bounded q_cmd`.

The P6.4 RL smoke still does not reproduce torque-level PD control. It applies bounded joint position targets through Isaac Lab only for reset/step sanity.
# P6.4.1 Follow-On

The trainer-compatible source skeleton calls the existing P6.2/P6.3 CPG-to-IK command path and applies joint-position targets. This is not a torque-level PD reproduction claim.
