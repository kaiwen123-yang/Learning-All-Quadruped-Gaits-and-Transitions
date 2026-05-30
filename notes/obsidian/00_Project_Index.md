---
title: AllGaits Project Index
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-30T22:40:00+08:00
tags: [allgaits, index, reproduction]
source: project_bootstrap
status: active
---

# AllGaits Project Index

## 项目目标

在 Windows + WSL2 Ubuntu 22.04 环境中复现 [[AllGaits_2411_04787v1]]，形成代码、实验结果、环境审计、问题记录和知识网络。

## 当前阶段

- P0: done
- P1/P1.1: done
- P1.2: local PDF alignment and [[Paper_Claim_Traceability]] done
- P3: [[IsaacGym_Feasibility_Plan]] done, P3.1.1 closure complete via [[P3_1_1_Strict_Legacy_Closure_Log]] and [[IsaacGym_Strict_Route_Final_Decision]]
- P3.2: cancelled/no-go after strict `sm_120` blocker
- P4: [[IsaacLab_Engineering_Port_Route]] in progress; Go2 asset/mapping done; P4.1 install completed under [[WSL_Memory_Recheck_24G]] policy; import/headless blocked by [[Issue_20260530_2240_isaacsim_eula_import_gate]]

## 路径索引

- REPO_ROOT: `/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions`
- WORKSPACE_ROOT: `/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions`
- OBSIDIAN_VAULT_DIR: `/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions/notes/obsidian`

## 论文索引

- [[AllGaits_2411_04787v1]]
- [[Paper_Figures_Index]]
- [[Paper_Reading_Log]]
- [[PDF_Source_Alignment]]
- [[Paper_Local_Verification_Log]]
- [[Paper_Claim_Traceability]]

## 方法索引

- [[CPG_Rhythm_Generation]]
- [[Gait_Coupling_Matrices]]
- [[Pattern_Formation]]
- [[MDP_Action_Observation_Reward]]
- [[PPO_Training_Setup]]
- [[Cost_of_Transport_COT]]
- [[Evaluation_Protocol]]
- [[Sim_to_Real_Boundary]]
- [[Strict_vs_Port_Strategy]]
- [[Strict_IsaacGym_Reproduction_Route]]
- [[IsaacLab_Engineering_Port_Route]]
- [[AllGaits_to_Go2_Mapping]]
- [[AllGaits_to_Go2_Port_Decision]]
- [[IsaacGym_Strict_Route_Final_Decision]]

## 环境索引

- [[WSL_Ubuntu22_CUDA_RTX5080]]
- [[Conda_Environment_Strategy]]
- [[IsaacGym_Legacy_Risk]]
- [[IsaacLab_Port_Risk]]
- [[IsaacGym_Feasibility_Plan]]
- [[IsaacGym_RTX5080_WSL22_Risk]]
- [[IsaacGym_Libpython_Closure_Gate]]
- [[IsaacGym_Torch_SM120_Test]]
- [[IsaacLab_Install_Log]]
- [[IsaacLab_Import_Test]]
- [[IsaacLab_Empty_Scene_Headless_Test]]
- [[IsaacLab_Torch_Blackwell_Test]]
- [[WSL_Memory_Recheck_24G]]

## 复现日志索引

- [[Source_Code_Survey]]
- [[Bootstrap_Log]]
- [[Minimal_CPG_Reproduction_Log]]
- [[Figure3_Timing_Audit]]
- [[P3_1_Install_Import_Headless_Log]]
- [[P3_1_1_Strict_Legacy_Closure_Log]]
- [[P4_IsaacLab_Go2_Port_Log]]
- [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]]
- [[Go2_URDF_Asset_Audit]]
- [[Go2_URDF_Normalization]]
- [[Go2_URDF_Import_Smoke]]

## Issue 索引

- [[Issue_20260530_1520_wsl_parallel_timeout]]
- [[Issue_20260530_1530_local_pdf_parser_missing]]
- [[Issue_20260530_1540_pytest_path]]
- [[Issue_20260530_1545_matplotlib_axes3d_warning]]
- [[Issue_20260530_1650_fig3_timing_mapping]]
- [[Issue_20260530_1730_b_traceability_subagent_timeout]]
- [[Issue_20260530_1735_shell_workspace_variable_expansion]]
- [[Issue_20260530_1740_conda_path_uncertain]]
- [[Issue_20260530_1828_shell_grep_regex_split]]
- [[Issue_20260530_1945_isaacgym_import_libpython]]
- [[Issue_20260530_2027_isaacgym_torch_sm120]]
- [[Issue_20260530_2100_isaaclab_wsl_memory_below_minimum]]
- [[Issue_20260530_2105_go2_config_joint_case_mismatch]]
- [[Issue_20260530_2240_isaacsim_eula_import_gate]]

## 结果索引

- [[Minimal_CPG_Smoke_Test]]
- [[Gait_Timing_Figures]]

## Git

- Branch: `repro/isaaclab-install-headless-go2-gate-24g`
- Latest commit: pending longtask integration commit
