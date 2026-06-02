# Reproduction Status

The strict AllGaits paper reproduction is not complete.

Current confirmed status:

- Strict Isaac Gym route: blocked on legacy Torch / RTX 5080 SM120 compatibility.
- Isaac Lab + Go2 route: engineering port, not strict reproduction.
- P6.5: minimum 1-env/1-iteration training-loop smoke passed.
- P6.6/P7/P8: this round was blocked before runtime by WSL exec unavailability.

Allowed claim:

- The engineering-port minimum training-loop smoke has been reached.

Forbidden claim:

- Strict paper reproduction.
- Paper-scale training.
- COT reproduction.
- Locomotion performance.
- Convergence.
- Gait learning.
- Real robot safety.
