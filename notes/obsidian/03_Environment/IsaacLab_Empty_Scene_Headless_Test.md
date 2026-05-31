---
title: IsaacLab Empty Scene Headless Test
created: 2026-05-30T22:40:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, isaaclab, headless, blocker]
source: p4_1_2_dependency_repair_headless_go2
status: failed_missing_next_dependency
---

# IsaacLab Empty Scene Headless Test

P4.1.2 retried the official command after repairing `flatdict` and `gymnasium`:

`./isaaclab.sh -p scripts/tutorials/00_sim/create_empty.py --headless`

The script reached Isaac Sim / Isaac Lab startup, then logged:

`ModuleNotFoundError: No module named 'prettytable'`

Local Isaac Lab `setup.py` lists `prettytable==3.3.0`, but it was not installed because it was outside the approved P4.1.2 allowlist.

## P4.1.3

P4.1.3 installed `prettytable==3.3.0`. `wcwidth==0.7.0` was already present and was not installed in this round.

The official empty-scene command then failed on the next missing module:

`ModuleNotFoundError: No module named 'hid'`

`hid` was not installed because it was outside the P4.1.3 allowlist.

The official tutorial loops while the app is running; timeout did not clean the child process, so the residual headless process was killed to preserve the no-long-simulation boundary.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[IsaacLab_PrettyTable_Repair]] [[IsaacLab_Resolver_Conflicts]] [[IsaacLab_Empty_Scene_Headless_Test]] [[00_Project_Index]] [[Issue_20260531_0015_isaaclab_dependency_or_headless_prettytable]] [[Issue_20260531_0042_isaaclab_prettytable_or_headless_hid]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5

The official `create_empty.py` timeout is a `clean_start_timeout_candidate` because the official tutorial loops while the app is running. A finite shutdown script was added to test bounded reset, step, and close behavior.

Finite result: `failed`, `finite_empty_scene_timeout`. The log reached AppLauncher and SimulationContext-related output but did not reach the finite setup-complete marker or write JSON. Official timeout reinterpretation remains `still_unknown`.

Related: [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]] [[Issue_20260531_1235_finite_empty_scene_or_go2_timeout]] [[P4_1_5_Finite_Empty_Scene_Go2_Gate_Log]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->
