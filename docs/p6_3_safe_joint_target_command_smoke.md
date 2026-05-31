# P6.3 Safe Joint Target Command Smoke

P6.3 sends only joint-position targets through Isaac Lab:

`set_joint_position_target -> write_data_to_sim -> sim.step(render=False) -> update`.

Safety gates:

- CPU-only `SimulationCfg(device="cpu")`.
- Parent/child process isolation with timeout.
- Runtime joint-name validation before command.
- Joint-limit validation before command.
- Max runtime delta `<=0.03 rad`.
- No torque command.
- No velocity command.
- No video.
- No training.
- No real robot control.

Clean close remains unresolved. The passing classification is controlled termination: the child writes JSON before `simulation_app.close()`, then the parent terminates the child process group if close hangs.
