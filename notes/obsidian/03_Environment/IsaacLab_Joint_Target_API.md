---
title: IsaacLab Joint Target API
created: 2026-05-31T21:40:00+08:00
updated: 2026-05-31T21:40:00+08:00
tags: [isaaclab, articulation, joint-target, p6-2]
source: reports/p6_2/isaaclab_articulation_action_api.md
status: done
---

# IsaacLab Joint Target API

Local Isaac Lab source exposes the path used by [[Go2_Joint_Target_Smoke]]:

`set_joint_position_target -> write_data_to_sim -> sim.step -> update`

Runtime joint names must still be validated via `joint_names` / `find_joints` before setting targets.

This API belongs to [[IsaacLab_Engineering_Port_Route]]. It does not imply strict [[IsaacGym_Strict_Route_Final_Decision]], training readiness, or real robot safety.
