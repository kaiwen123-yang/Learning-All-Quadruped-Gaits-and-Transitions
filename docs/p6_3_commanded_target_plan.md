# P6.3 Commanded Target Plan

The commanded target planner computes one conservative command snapshot per gait from:

`a=[mu, omega] -> CPG -> pattern formation -> IK -> q_des -> runtime blend -> q_cmd`.

Runtime cap:

- `max_runtime_joint_delta_rad=0.03`
- Blend policy: `q_cmd = q_neutral + alpha * (q_des - q_neutral)`, with `alpha=min(1, max_runtime_delta/raw_max_delta)`.
- Implementation uses a small safety factor so planned commands stay below the cap.

Planner result:

- status: `passed`
- selected single gait: `trot`
- all 9 gaits planned: `true`
- all 9 gaits passed joint-limit validation after blending.

The planner is offline only. It does not import Isaac Lab, start simulation, train, or send robot commands.
