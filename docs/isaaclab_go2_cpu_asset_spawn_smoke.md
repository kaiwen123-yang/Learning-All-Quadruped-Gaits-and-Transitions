# Isaac Lab Go2 CPU Asset Spawn Smoke

Generated: 2026-05-31

## P4.3 Status

`passed_cpu_parent_child_one_step`

After USD conversion, P4.3 spawned the Go2 USD at `/World/Go2` using Isaac Lab's `UsdFileCfg` in a CPU-only `SimulationCfg(device="cpu")` scene.

Smoke result:

- `asset_spawn_success=true`
- `reset_success=true`
- `step_count_completed=1`
- `child_json_written=true`
- `close_called=true`
- `close_returned=false`
- `parent_terminated_child=true`
- `leftover_process_absent=true`

The clean close issue is still unresolved. Isaac-based Go2 smoke tests must keep using parent/child process isolation and bounded timeout cleanup until a separate shutdown fix is proven.

The GPU reset path remains unresolved with prior PhysX GPU pipeline warnings. This CPU-only result is an engineering-port smoke, not a strict paper reproduction result.
