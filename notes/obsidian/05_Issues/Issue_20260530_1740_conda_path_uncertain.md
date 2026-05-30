---
title: Conda Path Uncertain
created: 2026-05-30T17:40:00+08:00
updated: 2026-05-30T17:40:00+08:00
tags: [issue, allgaits, conda, isaac-gym]
source: isaacgym_feasibility_review
status: open
---

# Conda Path Uncertain

## 现象

The previous audit summary said conda was available, but raw audit output and P3 feasibility review indicate `conda` may not be on PATH.

## 触发命令

Environment audit review for [[IsaacGym_Feasibility_Plan]].

## 报错原文

`conda: command not found` in raw audit context.

## 初步判断

Do not assume conda is usable until the executable path is verified.

## 解决方案

Record in [[Conda_Environment_Strategy]] and wait for user approval/path before P3.1.

## 验证方式

Pending user-approved P3.1 setup.

## 是否复发

Open.

## 相关链接

[[IsaacGym_Feasibility_Plan]], [[IsaacGym_RTX5080_WSL22_Risk]]

## 相关笔记

[[Strict_IsaacGym_Reproduction_Route]]
