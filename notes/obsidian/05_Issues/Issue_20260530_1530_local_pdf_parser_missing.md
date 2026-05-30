---
title: Local PDF Parser Missing
created: 2026-05-30T15:30:00+08:00
updated: 2026-05-30T15:35:00+08:00
tags: [issue, allgaits, paper]
source: python_import_check
status: open
---

# Local PDF Parser Missing

## 现象

The audit Python environment does not have local PDF parsing libraries.

## 触发命令

`python3 -c "import importlib.util; ..."`

## 报错原文

`PyPDF2 missing`, `pypdf missing`, `pdfminer missing`, `fitz missing`.

## 初步判断

The local PDF exists, but page-exact local extraction needs an approved dependency or external tool. P0 cannot install dependencies.

## 解决方案

Use OpenReview PDF text for first-stage decomposition and record that local PDF parsing remains unresolved.

## 验证方式

Paper facts were cross-checked against OpenReview PDF text. No local parser was installed.

## 是否复发

Open until a parser/tool is approved and available.

## 相关链接

- [[Paper_Reading_Log]]
- [[AllGaits_2411_04787v1]]

## 相关笔记

[[CPG_Rhythm_Generation]], [[Gait_Coupling_Matrices]], [[Pattern_Formation]]
