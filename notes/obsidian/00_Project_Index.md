---
title: AllGaits Project Index
created: 2026-05-30T15:35:00+08:00
updated: 2026-05-31T00:45:00+08:00
tags: [allgaits, index, reproduction]
source: project_bootstrap
status: active
---

# AllGaits Project Index

## 椤圭洰鐩爣

鍦?Windows + WSL2 Ubuntu 22.04 鐜涓鐜?[[AllGaits_2411_04787v1]]锛屽舰鎴愪唬鐮併€佸疄楠岀粨鏋溿€佺幆澧冨璁°€侀棶棰樿褰曞拰鐭ヨ瘑缃戠粶銆?
## 褰撳墠闃舵

- P0: done
- P1/P1.1: done
- P1.2: local PDF alignment and [[Paper_Claim_Traceability]] done
- P3: [[IsaacGym_Feasibility_Plan]] done, P3.1.1 closure complete via [[P3_1_1_Strict_Legacy_Closure_Log]] and [[IsaacGym_Strict_Route_Final_Decision]]
- P3.2: cancelled/no-go after strict `sm_120` blocker
- P4: [[IsaacLab_Engineering_Port_Route]] in progress; Go2 asset/mapping done; P4.1 install completed under [[WSL_Memory_Recheck_24G]] policy; import/headless blocked by [[Issue_20260530_2240_isaacsim_eula_import_gate]]

## 璺緞绱㈠紩

- REPO_ROOT: `/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions`
- WORKSPACE_ROOT: `/mnt/c/Users/ykw/Desktop/娉涙簮瀹氫綅涓庣粍鍚堝鑸?Learning-All-Quadruped-Gaits-and-Transitions`
- OBSIDIAN_VAULT_DIR: `/mnt/c/Users/ykw/Desktop/娉涙簮瀹氫綅涓庣粍鍚堝鑸?Learning-All-Quadruped-Gaits-and-Transitions/notes/obsidian`

## 璁烘枃绱㈠紩

- [[AllGaits_2411_04787v1]]
- [[Paper_Figures_Index]]
- [[Paper_Reading_Log]]
- [[PDF_Source_Alignment]]
- [[Paper_Local_Verification_Log]]
- [[Paper_Claim_Traceability]]

## 鏂规硶绱㈠紩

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

## 鐜绱㈠紩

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

## P6.4.3 PXR Import / RSL-RL Entrypoint Compatibility

- [[P6_4_3_PXR_Import_RSL_RL_Entrypoint_Gate]]
- [[PXR_Dependency_Metadata_Audit]]
- [[IsaacLab_Wrapper_Python_Path]]
- [[RSL_RL_Config_Discovery_Smoke]]
- [[Trainer_Compatible_Reset_Step_Smoke]]
- [[P6_5_Readiness_Decision]]
- [[No_Training_Boundary]]
- [[Issue_20260602_1330_p6_4_3_pxr_provider_not_confirmed]]

## 澶嶇幇鏃ュ織绱㈠紩

- [[Source_Code_Survey]]
- [[Bootstrap_Log]]
- [[Minimal_CPG_Reproduction_Log]]
- [[Figure3_Timing_Audit]]
- [[P3_1_Install_Import_Headless_Log]]
- [[P3_1_1_Strict_Legacy_Closure_Log]]
- [[P4_IsaacLab_Go2_Port_Log]]

## P6.2 IK/PD Command Path

- [[P6_2_IK_PD_Command_Path_Design_Gate]]
- [[Go2_URDF_Kinematic_Chains]]
- [[AllGaits_PatternFormation_to_IK]]
- [[Go2_IK_Solver_Design]]
- [[PD_Command_Path_Boundary]]
- [[Command_Safety_Limits]]
- [[IsaacLab_Joint_Target_API]]
- [[Go2_Joint_Target_Smoke]]

## P6.3 Commanded Reset Step Smoke

- [[P6_3_AllGaits_Go2_Commanded_Reset_Step]]
- [[Safe_Joint_Target_Command_Smoke]]
- [[AllGaits_Command_Path_Runtime_Smoke]]
- [[Joint_Reorder_Runtime_Validation]]
- [[No_Performance_Claim_Boundary]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:START -->

## P4.1.5 Finite Empty Scene Go2 Gate

- [[IsaacLab_Finite_Empty_Scene_Shutdown_Test]]: `failed_finite_empty_scene_timeout`
- [[IsaacLab_Empty_Scene_Headless_Test]]: official timeout remains `clean_start_timeout_candidate`, finite confirmation failed
- [[P4_1_5_Finite_Empty_Scene_Go2_Gate_Log]]: Go2 normalization/import and P5 skipped
- [[Issue_20260531_1235_finite_empty_scene_or_go2_timeout]]

Related: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]]

<!-- P4_1_5_FINITE_EMPTY_SCENE_GO2_GATE:END -->

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:START -->

## P4.1.6 Progressive Empty Scene Debug

- [[IsaacLab_Progressive_Empty_Scene_Debug]]: `blocked_at_reset`
- [[AppLauncher_Only_Test]]: `passed`
- [[SimulationContext_Construct_Test]]: `passed`
- [[EmptyScene_Reset_Step_Close_Test]]: `reset_timeout`
- [[P4_1_6_Progressive_Empty_Scene_Debug_Log]]
- [[Issue_20260531_1324_progressive_empty_scene_reset_timeout]]

Related: [[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] [[IsaacLab_Empty_Scene_Headless_Test]] [[Go2_URDF_Normalization]] [[Go2_URDF_Import_Smoke]]

<!-- P4_1_6_PROGRESSIVE_EMPTY_SCENE_DEBUG:END -->
- [[P4_1_IsaacLab_Install_Headless_Go2_Gate_24G_Log]]
- [[Go2_URDF_Asset_Audit]]
- [[Go2_URDF_Normalization]]
- [[Go2_URDF_Import_Smoke]]



## P6.4.1 Runtime Resume

- [[P6_4_1_Trainer_Compatible_Env_Integration]]: partial, static passed, runtime config discovery failed.
- [[RSL_RL_Config_Discovery_Smoke]]: failed on missing `warp` during env cfg and agent cfg entry point imports.
- [[Trainer_Compatible_Reset_Step_Smoke]]: skipped because config discovery failed first.
- [[No_Training_Boundary]]: active.
- [[Issue_20260602_1208_p6_4_1_runtime_resume_rsl_rl_warp_missing]]: open.



## P6.4.2 Warp Import / RSL-RL Config Compatibility

- [[P6_4_2_Warp_Import_RSL_RL_Config_Gate]]: partial, `warp` fixed, config discovery blocked on missing `pxr`.
- [[Warp_Dependency_Metadata_Audit]]: `warp-lang` confirmed and installed in conda env only.
- [[RSL_RL_Config_Discovery_Smoke]]: failed after warp fix on missing `pxr`.
- [[Trainer_Compatible_Reset_Step_Smoke]]: skipped because discovery failed.
- [[P6_5_Readiness_Decision]]: not ready.
- [[Issue_20260602_1246_p6_4_2_rsl_rl_config_discovery_missing_pxr]]: open.

## Issue 绱㈠紩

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

## 缁撴灉绱㈠紩

- [[Minimal_CPG_Smoke_Test]]
- [[Gait_Timing_Figures]]

## Git

- Branch: `repro/isaaclab-prettytable-headless-go2-retry`
- Latest commit: pending P4.1.3 commit

## P4.1.1 IsaacLab EULA Path Guard Retry

- [[IsaacLab_EULA_Gate]]: done
- [[Path_Encoding_Guard]]: done
- [[IsaacLab_Import_Test]]: passed
- [[IsaacLab_Torch_Blackwell_Test]]: passed
- [[IsaacLab_Empty_Scene_Headless_Test]]: failed on missing flatdict / gymnasium
- [[Go2_URDF_Normalization]]: skipped
- [[Go2_URDF_Import_Smoke]]: skipped
- [[Issue_20260530_2333_isaaclab_empty_scene_missing_deps]]: open
- [[P4_1_1_IsaacLab_EULA_Path_Guard_Retry_Log]]



## P4.1.2 Dependency Repair Headless Go2

- [[IsaacLab_Dependency_Repair]]: approved deps repaired
- [[IsaacLab_Import_Test]]: passed
- [[IsaacLab_Torch_Blackwell_Test]]: passed
- [[IsaacLab_Empty_Scene_Headless_Test]]: failed on missing `prettytable`
- [[Go2_URDF_Normalization]]: skipped
- [[Go2_URDF_Import_Smoke]]: skipped
- [[Issue_20260531_0015_isaaclab_dependency_or_headless_prettytable]]: open
- [[Issue_20260531_0007_isaaclab_dependency_or_headless_pip_packaging]]: open
- [[P4_1_2_Dependency_Repair_Headless_Go2_Log]]

## P4.1.3 PrettyTable Repair Headless Go2

- [[IsaacLab_PrettyTable_Repair]]: done
- [[IsaacLab_Resolver_Conflicts]]: documented / not repaired
- [[IsaacLab_Import_Test]]: passed
- [[IsaacLab_Torch_Blackwell_Test]]: passed
- [[IsaacLab_Empty_Scene_Headless_Test]]: failed on missing `hid`
- [[Go2_URDF_Normalization]]: skipped
- [[Go2_URDF_Import_Smoke]]: skipped
- [[Issue_20260531_0042_isaaclab_prettytable_or_headless_hid]]: open
- [[P4_1_3_PrettyTable_Repair_Headless_Go2_Log]]

## P4.1.7 Reset Runtime Variant Debug

- [[IsaacLab_Reset_Runtime_Variant_Debug]]: CPU reset reached fter_reset; one-step confirmation pending.
- [[PhysX_GPU_Pipeline_Reset_Warnings]]: CUDA/default reset variants hang after GPU solver/broadphase fallback warnings.
- [[Reset_CPU_vs_CUDA_Variant]]: CPU reset path differs from CUDA reset path.
- [[P4_1_7_Reset_Runtime_Debug_Log]]: reproduction log and boundaries.

## P4.1.8 CPU Step Confirmation

- [[IsaacLab_CPU_Reset_Step_Confirmation]]: CPU reset and finite stepping passed.
- [[IsaacLab_Shutdown_Close_Hang]]: close remains a controlled shutdown blocker.
- [[Reset_CPU_vs_CUDA_Variant]]: CPU step path differs from unresolved CUDA reset path.
- [[P4_1_8_CPU_Step_Confirmation_Log]]: gate log and safety boundaries.

## P4.1.9 Shutdown Policy And Go2 Normalization

- [[IsaacLab_CPU_Shutdown_Cleanup_Policy]]: parent/child cleanup policy for CPU-only Isaac smoke.
- [[Process_Isolated_CPU_Smoke_Runner]]: child writes step JSON before close; parent controls cleanup.
- [[IsaacLab_Shutdown_Close_Hang]]: clean close remains unresolved.
- [[Go2_URDF_Normalization]]: pure file-level normalization passed.
- [[P4_1_9_CPU_Shutdown_Go2_Normalization_Log]]: gate log and boundaries.

## P6.6/P7/P8 Closure Attempt

- [[Megarun_P6_6_P7_P8]]: blocked by WSL exec unavailability.
- [[P6_6_Closure_Evidence_Package]]: partial blocker documentation.
- [[P7_Evaluation_Logging_Harness]]: planned but not run.
- [[P8_Small_Controlled_Training_Smoke]]: skipped; readiness false.
- [[Claim_Boundary_Matrix]]: current allowed/forbidden claim matrix.
- [[Environment_Known_Issues]]: WSL, pip check, packaging/psutil, GPU reset notes.
- [[Issue_20260602_1643_megarun_p6_6_p7_p8_wsl_exec_unavailable]]: open issue.
