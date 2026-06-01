# P6.4 Official Isaac Lab Training Stack Smoke

Status: `done`.

This smoke verifies only that the official Isaac Lab RSL-RL training stack can start under a tiny CPU-only configuration. It is not AllGaits, not Go2, and not a paper reproduction result.

Command shape:

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
./isaaclab.sh -p scripts/reinforcement_learning/rsl_rl/train.py \
  --task Isaac-Cartpole-Direct-v0 \
  --headless \
  --device cpu \
  --num_envs 1 \
  --max_iterations 1 \
  --logger tensorboard
```

Result: `official_training_smoke_passed`.

Observed details:

- Backend: `rsl_rl`.
- Task: `Isaac-Cartpole-Direct-v0`.
- Device: CPU simulation.
- Environments: `1`.
- Iterations: `1`.
- Video: disabled.
- Online logging: disabled; tensorboard logger only.

Isaac Sim spawned an `omni.telemetry.transmitter` helper after the official smoke. It ignored SIGTERM and was cleaned with a targeted SIGKILL for that exact PID. No training or simulation process remained alive afterward.

This only proves the training stack can start. It does not prove AllGaits, does not prove Go2, does not prove locomotion, and does not reproduce paper results.
