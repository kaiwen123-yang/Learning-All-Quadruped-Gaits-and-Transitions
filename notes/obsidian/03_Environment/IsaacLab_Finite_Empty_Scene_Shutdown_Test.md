---
title: IsaacLab Finite Empty Scene Shutdown Test
created: 2026-05-31T12:35:00+08:00
updated: 2026-05-31T12:35:00+08:00
tags: [allgaits, isaaclab, headless, p4-1-5]
source: p4_1_5_finite_empty_scene_go2_gate
status: failed_finite_empty_scene_timeout
---

# IsaacLab Finite Empty Scene Shutdown Test

## Goal

Disambiguate the official `create_empty.py` timeout by using a bounded local script that launches AppLauncher, creates SimulationContext, resets, steps 20 times, and explicitly closes the app.

## Command

```bash
cd /home/kaiwen/allgaits_workspace/external/IsaacLab
timeout 180s ./isaaclab.sh -p /home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions/scripts/test_isaaclab_empty_scene_finite_shutdown.py \
  --headless \
  --num_steps 20 \
  --dt 0.01 \
  --output-json /mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/reports/isaaclab_finite_empty_scene_shutdown_result.json
```

## Result

- Status: `failed`
- Failure type: `finite_empty_scene_timeout`
- `reset_success=false`
- `step_count_completed=0`
- `close_called=false`
- Runtime JSON written by script: `false`
- Leftover process after recovery: `false`

The log reached AppLauncher and SimulationContext-related output, then did not reach the finite setup-complete marker before the bounded command window was exceeded.

## Interpretation

The official `create_empty.py` timeout remains `clean_start_timeout_candidate`, not a pass. Finite confirmation failed, so official timeout reinterpretation remains `still_unknown`.

## Related

[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]] [[IsaacLab_Empty_Scene_Headless_Test]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]] [[Issue_20260531_1235_finite_empty_scene_or_go2_timeout]]
