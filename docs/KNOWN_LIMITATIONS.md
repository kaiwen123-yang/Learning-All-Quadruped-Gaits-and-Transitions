# Known Limitations

- Strict Isaac Gym reproduction remains blocked.
- Isaac Lab + Go2 is an engineering port, not the original Go1/Isaac Gym experiment.
- P6.5 only proves a tiny training loop can start and exit.
- P7 logging/evaluation did not run in this blocked round.
- P8 small controlled training did not run in this blocked round.
- Clean Isaac close remains controlled by parent/child termination policy.
- GPU reset path remains unresolved.
- `pip check` is known to remain non-clean from earlier environment state.
- `packaging==26.2` and `psutil==7.2.2` conflicts were not repaired.
- No real robot safety validation exists.
