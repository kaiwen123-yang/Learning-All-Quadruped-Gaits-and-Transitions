---
title: Matplotlib Axes3D Warning
created: 2026-05-30T15:45:00+08:00
updated: 2026-05-30T15:45:00+08:00
tags: [issue, allgaits, matplotlib]
source: plot_smoke_run
status: mitigated
---

# Matplotlib Axes3D Warning

## 现象

Plotting scripts completed, but Matplotlib warned that `Axes3D` could not be imported.

## 触发命令

`python3 scripts/plot_gait_timings.py`

`python3 scripts/smoke_cpg.py`

## 报错原文

`UserWarning: Unable to import Axes3D. This may be due to multiple versions of Matplotlib being installed...`

## 初步判断

The warning is likely caused by mixed system/user Matplotlib packages. First-stage plots are 2D and do not require `Axes3D`.

## 解决方案

Filter this exact warning in the 2D plotting scripts.

## 验证方式

Rerun plotting and smoke scripts.

## 是否复发

Mitigated for project scripts.

## 相关链接

- [[Gait_Timing_Figures]]
- [[Minimal_CPG_Smoke_Test]]

## 相关笔记

[[CPG_Rhythm_Generation]], [[Pattern_Formation]]
