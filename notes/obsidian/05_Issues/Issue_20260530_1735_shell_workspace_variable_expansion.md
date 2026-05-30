---
title: Shell Workspace Variable Expansion
created: 2026-05-30T17:35:00+08:00
updated: 2026-05-30T17:40:00+08:00
tags: [issue, allgaits, wsl, paths]
source: integration_worker
status: mitigated
---

# Shell Workspace Variable Expansion

## 现象

A Windows-to-WSL command expanded `WORKSPACE_ROOT` to an empty value and attempted `/papers`.

## 触发命令

PDF archival shell command crossing PowerShell and WSL quoting boundaries.

## 报错原文

`mkdir: cannot create directory '/papers': Permission denied`

## 初步判断

Cross-shell quoting was unsafe for this path.

## 解决方案

Used Python standard library path handling to archive the PDF safely.

## 验证方式

Archived PDF exists and sha256 matches [[PDF_Source_Alignment]].

## 是否复发

Mitigated; prefer script-based path handling.

## 相关链接

[[PDF_Source_Alignment]]

## 相关笔记

[[AllGaits_2411_04787v1]]
