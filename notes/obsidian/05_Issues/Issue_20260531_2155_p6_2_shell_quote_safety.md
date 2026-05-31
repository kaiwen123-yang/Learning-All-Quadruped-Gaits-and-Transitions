---
title: P6.2 shell quote safety issue
created: 2026-05-31
updated: 2026-05-31
tags:
  - allgaits
  - p6_2
  - safety
  - shell
source: LONGRUN_P6_2_IK_PD_COMMAND_PATH_DESIGN_SAFE
status: documented
---

# P6.2 shell quote safety issue

During final safety review, a staged grep command containing shell metacharacters was malformed at the shell boundary and invoked the `apt` CLI without sudo. The command failed with permission/lock errors, installed nothing, and made no system changes.

This does not affect the P6.2 command-path evidence, but it is a process issue for [[P6_2_IK_PD_Command_Path_Design_Gate]].

Mitigation:
- Use base64-wrapped bash scripts for staged grep patterns containing `|`, spaces, or other shell metacharacters.
- Keep [[Command_Safety_Limits]], [[IsaacLab_Joint_Target_API]], and [[No_Performance_Claim_Boundary]] evidence separate from shell-review tooling.
- No package install, trainer backend install, or system modification was performed.
