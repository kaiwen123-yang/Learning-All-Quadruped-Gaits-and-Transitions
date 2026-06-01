# P6.4 RL Runtime Boundary

Status: `done`.

All P6.4 AllGaits-Go2 runtime commands must satisfy:

- CPU-only simulation.
- Parent/child process isolation.
- Timeout required.
- `num_envs <= 1`.
- `max_iterations <= 1`.
- Reset/step smoke steps `<= 20`.
- No GPU reset path.
- No real robot control.
- No video.
- No online logging.

The known Isaac shutdown behavior remains:

- `simulation_app.close()` may not return.
- The child writes JSON before close.
- The parent terminates only the child process group when close hangs.

GPU reset remains unresolved. P6.4 does not add a GPU reset path.
