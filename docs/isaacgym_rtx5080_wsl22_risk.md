# Isaac Gym RTX5080 WSL22 Risk

## Summary

Strict Isaac Gym reproduction is risky on the current setup because the paper-era stack is legacy and the local machine is newer:

- GPU: RTX 5080 Laptop GPU
- OS/runtime: WSL2 Ubuntu 22.04
- Current Python: 3.10.12
- WSL visible memory: about 15 GiB

## Specific Risks

- Isaac Gym Preview 4 may not fully support RTX 5080 generation behavior under WSL2.
- Ubuntu 22.04 differs from many older Isaac Gym/legged_gym setup assumptions.
- Current Python 3.10 should not be used for the legacy strict route.
- Large environment counts may hit WSL memory limits.
- Headless rendering or GPU pipeline may fail independently of Python import.

## Mitigation

- Use isolated `allgaits-igym-py38`.
- Validate import first.
- Validate one headless sample second.
- Start with 128/256 envs, not 4096.
- Record all failures as Obsidian issue notes and docs issue log entries.
- Use Isaac Lab only as a clearly labeled engineering port if strict route fails.
