---
title: WSL Parallel Timeout
created: 2026-05-30T15:20:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [issue, allgaits, wsl]
source: codex_command_log
status: mitigated
---

# WSL Parallel Timeout

## 现象

Multiple concurrent `wsl.exe` calls from the Windows Codex host timed out with WSL service errors.

## 触发命令

Parallel reconnaissance commands for `git remote -v` and branch listing.

## 报错原文

`Wsl/Service/0x8007274c` and `Wsl/Service/E_UNEXPECTED`.

## 初步判断

WSL service startup/IPC is unreliable under concurrent `wsl.exe` invocations in this desktop context.

## 解决方案

Run WSL commands serially through `wsl.exe -d Ubuntu-22.04 -- bash -lc ...`.

## 验证方式

Serial Git, bootstrap, and environment audit commands succeeded.

## 是否复发

Not observed after switching to serial commands.

## 相关链接

- [[Bootstrap_Log]]
- [[WSL_Ubuntu22_CUDA_RTX5080]]

## 相关笔记

[[AllGaits_2411_04787v1]]
