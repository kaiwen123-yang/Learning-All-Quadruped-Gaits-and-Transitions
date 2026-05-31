# P6.1 Official Training Stack Smoke

## 2026-05-31 status

- selected script: `scripts/reinforcement_learning/rsl_rl/train.py`
- selected task: `Isaac-Cartpole-v0`
- selected backend: `rsl_rl`
- num_envs: 1
- max_iterations: 1
- attempted: false
- result: skipped
- failure_type: `official_training_dependency_missing`

The official training stack smoke was not launched because the trainer backend
modules are missing and the wider `pip check` result remains unhealthy. No
trainer `--help` command was launched while the dependency gate is closed.
