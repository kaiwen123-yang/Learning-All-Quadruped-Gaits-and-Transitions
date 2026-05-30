---
title: Fig3 Timing Mapping Issue
created: 2026-05-30T16:50:00+08:00
updated: 2026-05-30T16:50:00+08:00
tags: [issue, allgaits, figure3, gait-timing]
source: P1.1_PAPER_CODE_CONSISTENCY_AUDIT
status: fixed
---

# Fig3 Timing Mapping Issue

## 现象

Amble in `src/allgaits/gaits.py` used `[FR, FL, HR, HL]=[0.5, 0.0, 0.7, 0.2]`.

## 触发命令

Manual P1.1 audit of Fig. 3 raw 2x2 values against code.

## 报错原文

No runtime exception. The mismatch was semantic:

```text
Fig. 3 Amble raw 2x2 = [[0.5, 0.0], [0.3, 0.8]]
mapping = [[FR, FL], [HR, HL]]
expected = [0.5, 0.0, 0.3, 0.8]
actual = [0.5, 0.0, 0.7, 0.2]
```

## 初步判断

First-round code transcribed the Amble hind-leg values incorrectly.

## 解决方案

Corrected Amble to `[0.5, 0.0, 0.3, 0.8]`, added explicit Fig. 3 raw timing constants, and added tests in `tests/test_paper_figure3_values.py`.

## 验证方式

Run:

```bash
python3 -m pytest
python3 scripts/audit_gait_matrices.py
```

## 是否复发

Fixed and covered by tests.

## 相关链接

- [[Figure3_Timing_Audit]]
- [[Gait_Coupling_Matrices]]

## 相关笔记

[[AllGaits_2411_04787v1]], [[CPG_Rhythm_Generation]]
