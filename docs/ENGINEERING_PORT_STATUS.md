# Engineering Port Status

The Isaac Lab + Go2 path is an engineering port of selected AllGaits components.

Carried completed gates:

- paper timing and gait matrix audits
- Go2 asset import/reset/step smoke
- CPG-to-IK-to-joint-target command path dry-runs
- all 9 gait commanded CPU-only snapshots
- RSL-RL backend availability
- AppLauncher bootstrap path for `pxr`
- trainer-compatible reset/step smoke
- P6.5 1-env/1-iteration training-loop smoke

Current blocker:

- WSL command execution is unavailable for the P6.6/P7/P8 extension run.

The port remains CPU-only and process-isolated for Isaac runtime smokes. It is not a real robot control stack.
