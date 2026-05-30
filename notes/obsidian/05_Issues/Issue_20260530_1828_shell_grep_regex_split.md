---
title: Shell Grep Regex Split
created: 2026-05-30T18:28:00+08:00
updated: 2026-05-30T18:28:00+08:00
tags: [issue, allgaits, qa, shell]
source: final_qa
status: mitigated
---

# Shell Grep Regex Split

## 现象

A QA `git grep` command containing pipe characters was split across the Windows-to-WSL shell boundary and attempted to run bare commands such as `git clone`, `wget`, `curl`, `apt install`, and `conda`.

## 触发命令

Safety scan command with a regex alternation passed through `wsl.exe -- bash -lc`.

## 报错原文

The commands failed with missing repository/URL, permission denied for apt lock, and command-not-found messages.

## 初步判断

No package was installed, no repository was cloned, no download occurred, no training ran, and no system CUDA/ROS/conda state was changed. The command form itself was unsafe.

## 解决方案

Use Python read-only file scanning instead of shell grep with pipe alternation across Windows/WSL.

## 验证方式

Final QA uses Python scans, `git diff --check`, PDF ignore checks, and large-file checks.

## 是否复发

Mitigated for this turn.

## 相关链接

[[IsaacGym_Feasibility_Plan]], [[Conda_Environment_Strategy]]

## 相关笔记

[[AllGaits_2411_04787v1]]
