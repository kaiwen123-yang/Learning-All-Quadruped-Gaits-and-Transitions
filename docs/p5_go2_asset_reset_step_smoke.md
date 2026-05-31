# P5.1 Go2 Asset Reset/Step Smoke

## 2026-05-31 result

- status: passed_controlled_termination
- script: `scripts/run_go2_asset_reset_step_parent.py`
- child: `scripts/run_go2_asset_reset_step_child.py`
- report: `reports/p5_p6/go2_asset_reset_step_parent_result.json`
- USD: `external/assets/go2_urdf/usd/go2_description_normalized_imported.usd`
- prim path: `/World/Go2`
- SimulationCfg device: `cpu`
- step_count_completed: 5
- training: false
- control action sent: false

The smoke spawned the existing Go2 USD, reset the CPU simulation, completed five
steps, wrote the child JSON before close, and then used parent-controlled
termination because `close()` did not return.
