---
title: Pytest Path Issue
created: 2026-05-30T15:40:00+08:00
updated: 2026-05-30T15:40:00+08:00
tags: [issue, allgaits, pytest]
source: pytest_run
status: fixed
---

# Pytest Path Issue

## 现象

`pytest` was not found as a shell executable. `python3 -m pytest` ran, but tests could not import `allgaits`.

## 触发命令

`pytest` and `python3 -m pytest`.

## 报错原文

`bash: line 1: pytest: command not found`

`ModuleNotFoundError: No module named 'allgaits'`

`PytestConfigWarning: Unknown config option: pythonpath`

## 初步判断

The WSL environment has pytest 6.2.5 as a Python module, but not a PATH executable. This pytest version does not honor the `pythonpath` option in `pyproject.toml`.

## 解决方案

Added `tests/conftest.py` to prepend `REPO_ROOT/src` to `sys.path`.

## 验证方式

Rerun `python3 -m pytest`.

## 是否复发

Fixed for local tests unless test layout changes.

## 相关链接

- [[Minimal_CPG_Reproduction_Log]]
- [[WSL_Ubuntu22_CUDA_RTX5080]]

## 相关笔记

[[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], [[Pattern_Formation]]
