#!/usr/bin/env python3
"""Write longrun P4.1.4-P6 reports, docs, and Obsidian notes."""

from __future__ import annotations

from datetime import datetime
import os
from pathlib import Path


RUN_ID = "LONGRUN_P4_1_4_TO_P6_SAFE_AUTOPROGRESS_DEPENDENCY_HEADLESS_GO2_PORT_AND_MICRO_TRAINING_SMOKE"
MARKER = "LONGRUN_P4_1_4_TO_P6_UPDATE"


def repo_root() -> Path:
    return Path(os.environ.get("ALLGAITS_REPO_ROOT", "/home/kaiwen/code/Learning-All-Quadruped-Gaits-and-Transitions"))


def workspace_root() -> Path:
    return Path(os.environ.get("ALLGAITS_WORKSPACE_ROOT", "/home/kaiwen/allgaits_workspace"))


def obsidian_root() -> Path:
    return Path(os.environ.get("OBSIDIAN_VAULT_DIR", workspace_root() / "notes" / "obsidian"))


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n", encoding="utf-8")


def upsert(path: Path, heading: str, body: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    start = f"<!-- {MARKER}:START -->"
    end = f"<!-- {MARKER}:END -->"
    section = f"{start}\n\n## {heading}\n\n{body.rstrip()}\n\n{end}\n"
    if path.exists():
        text = path.read_text(encoding="utf-8")
        if start in text and end in text:
            before = text.split(start, 1)[0].rstrip()
            after = text.split(end, 1)[1].lstrip()
            write(path, f"{before}\n\n{section}\n{after}".rstrip())
        else:
            write(path, f"{text.rstrip()}\n\n{section}")
    else:
        write(path, f"# {path.stem.replace('_', ' ')}\n\n{section}")


def note_frontmatter(title: str, status: str) -> str:
    now = datetime.now().isoformat(timespec="seconds")
    return "\n".join(
        [
            "---",
            f"title: {title}",
            f"created: {now}",
            f"updated: {now}",
            "tags:",
            "  - allgaits",
            "  - isaaclab",
            "  - longrun",
            "source: codex-longrun",
            f"status: {status}",
            "---",
            "",
        ]
    )


def upsert_note(path: Path, title: str, status: str, body: str) -> None:
    links = (
        "[[IsaacLab_Engineering_Port_Route]] [[IsaacGym_Strict_Route_Final_Decision]] "
        "[[AllGaits_to_Go2_Mapping]] [[Go2_URDF_Asset_Audit]] [[Go2_URDF_Normalization]] "
        "[[Go2_URDF_Import_Smoke]] [[IsaacLab_Dependency_Autogate]] "
        "[[IsaacLab_Empty_Scene_Headless_Test]] [[P5_AllGaits_CPG_to_IsaacLab_Task_Design]] "
        "[[IsaacLab_Training_Stack_Smoke]] [[AllGaits_Go2_Training_Smoke_Boundary]] "
        "[[No_Performance_Claim_Boundary]]"
    )
    if path.exists():
        existing = path.read_text(encoding="utf-8")
        content = existing if existing.startswith("---") else note_frontmatter(title, status) + existing
    else:
        content = note_frontmatter(title, status)
    start = f"<!-- {MARKER}:START -->"
    end = f"<!-- {MARKER}:END -->"
    section = f"{start}\n\n## Longrun Update\n\n{body.rstrip()}\n\nLinks: {links}\n\n{end}\n"
    if start in content and end in content:
        before = content.split(start, 1)[0].rstrip()
        after = content.split(end, 1)[1].lstrip()
        write(path, f"{before}\n\n{section}\n{after}".rstrip())
    else:
        write(path, f"{content.rstrip()}\n\n{section}")


def status_body() -> str:
    return "\n".join(
        [
            f"Run id: `{RUN_ID}`",
            "",
            "- Branch: `repro/longrun-isaaclab-headless-go2-p5-p6-safe`.",
            "- Strict Isaac Gym remains `blocked_on_torch_sm120`.",
            "- P3.2 strict Go1/legged_gym integration remains `cancelled/no_go`.",
            "- Isaac Lab route remains an engineering port, not strict reproduction.",
            "- Direct approved repair: `hidapi==0.14.0.post2`; `import hid` passed.",
            "- Autogate iteration 1: official empty scene next exposed missing local module `isaaclab`; repaired as local editable `isaaclab==0.54.2` with `--no-deps` only.",
            "- `packaging==26.2` and `psutil==7.2.2` were not modified.",
            "- Isaac Lab import passed after repairs.",
            "- Torch Blackwell smoke passed with `torch==2.7.0+cu128`, `torch.version.cuda==12.8`, CUDA available, capability `[12, 0]`.",
            "- Empty scene headless reached AppLauncher/SimulationContext but did not close inside the bounded window; classified as `empty_scene_headless_timeout_after_startup_needs_manual_review`.",
            "- The leftover empty-scene process was terminated after the outer tool timeout; no `create_empty` process remained.",
            "- Go2 URDF normalization/import were skipped because empty scene did not pass.",
            "- P5 skeleton was skipped because the Isaac Lab + Go2 asset gates did not pass.",
            "- P6.0 official training stack and AllGaits-Go2 micro-training were skipped.",
            "- No performance, convergence, paper reproduction, strict reproduction, or real robot safety claim is allowed.",
        ]
    )


def p5_body() -> str:
    return "\n".join(
        [
            "P5 was not implemented because the P4 empty-scene gate did not pass.",
            "",
            "Design retained for the next gated run:",
            "",
            "- Preserve AllGaits `LEG_ORDER=(FR, FL, HR, HL)`.",
            "- Map Go2 legs as `FR->FR`, `FL->FL`, `HR->RR`, `HL->RL`.",
            "- Keep action `a=[mu, omega] in R^8` with four `mu` and four `omega` values.",
            "- Reuse `src/allgaits/gaits.py`, `cpg.py`, and `pattern_formation.py`.",
            "- Leave Isaac Lab env base class, articulation binding, sensors, task registration, and trainer flags as TODO until gates pass.",
            "- Tests for any future skeleton must remain pure Python and must not require Isaac Lab, assets, or trainer dependencies.",
        ]
    )


def p6_body() -> str:
    return "\n".join(
        [
            "P6.0 was not attempted because empty-scene headless did not pass and P5 did not create a registered task.",
            "",
            "Read-only planning found official training entrypoints under Isaac Lab, including `rsl_rl/train.py`, `rl_games/train.py`, and `skrl/train.py`, with Cartpole task candidates.",
            "",
            "Current blocker for official training stack smoke: backend packages such as `rsl_rl`, `rl_games`, or `skrl` are not installed. No trainer package was installed in this run.",
            "",
            "AllGaits-Go2 simulated micro-training remains `skipped_task_not_registered`.",
            "",
            "Required boundaries: no paper result claim, no convergence claim, no locomotion quality claim, no real robot deployment claim.",
        ]
    )


def main() -> int:
    now = datetime.now().isoformat(timespec="seconds")
    rr = repo_root()
    wr = workspace_root()
    obs = obsidian_root()
    body = status_body()

    doc_map = {
        "docs/longrun_10h_execution_log.md": body,
        "docs/isaaclab_hidapi_repair.md": body,
        "docs/isaaclab_dependency_autogate.md": body,
        "docs/isaaclab_resolver_conflicts.md": "\n".join(
            [
                "Known resolver conflicts remain documented and unrepaired:",
                "",
                "- `isaaclab-rl 0.4.7` requires `packaging<24`; installed `packaging==26.2`.",
                "- `isaacsim-core 5.1.0.0` requires `packaging==23.0`; installed `packaging==26.2`.",
                "- `isaacsim-kernel 5.1.0.0` requires `psutil==5.9.8`; installed `psutil==7.2.2`.",
                "- After local `isaaclab==0.54.2 --no-deps`, pip check also lists missing optional/core declared dependencies. These were not installed because empty-scene runtime did not directly fail on them yet.",
                "",
                "Policy: do not modify `packaging` or `psutil` unless runtime explicitly fails because of them and a resolver decision report identifies a single safe version.",
            ]
        ),
        "docs/isaaclab_empty_scene_headless_test.md": body,
        "docs/isaaclab_import_test.md": "- Isaac Lab import passed after `hidapi` and local `isaaclab==0.54.2 --no-deps` repairs.",
        "docs/isaaclab_torch_blackwell_test.md": "- Torch Blackwell smoke passed: `torch==2.7.0+cu128`, CUDA `12.8`, available `true`, capability `[12, 0]`.",
        "docs/go2_urdf_normalization.md": "- Skipped in this run because empty-scene headless did not pass. Previous Go2 audit remains 29 links, 28 joints, 12 revolute, 16 fixed.",
        "docs/go2_urdf_import_smoke.md": "- Skipped in this run because empty-scene headless did not pass.",
        "docs/isaaclab_engineering_port_plan.md": body,
        "docs/strict_vs_port_strategy.md": "- Strict Isaac Gym remains blocked on `sm_120`; Isaac Lab + Go2 remains an engineering port and must not be described as strict reproduction.",
        "docs/p5_allgaits_cpg_to_isaaclab_task_design.md": p5_body(),
        "docs/p5_observation_action_reward_mapping.md": p5_body(),
        "docs/p5_go2_joint_order_and_leg_mapping.md": p5_body(),
        "docs/p5_cpg_policy_interface.md": p5_body(),
        "docs/p5_no_training_boundary.md": "- P5 produced no training code. Future P5 work must not start PPO or paper-scale training.",
        "docs/p6_simulated_training_smoke_plan.md": p6_body(),
        "docs/p6_official_training_stack_smoke.md": p6_body(),
        "docs/p6_allgaits_go2_reset_step_smoke.md": p6_body(),
        "docs/p6_allgaits_go2_training_smoke.md": p6_body(),
        "docs/p6_no_performance_claim_boundary.md": "- P6 was skipped. No performance, convergence, locomotion, COT, figure, or deployment claim is allowed.",
    }
    for rel, text in doc_map.items():
        upsert(rr / rel, "Longrun P4.1.4 To P6 Update", text)

    plan_update = "\n".join(
        [
            body,
            "",
            "PLAN statuses:",
            "",
            "- P4.1.4 hidapi repair: `done`.",
            "- P4.1.x dependency autogate: `partial_done_then_manual_review_timeout`.",
            "- P4.1.x empty scene headless: `manual_review_timeout_after_startup`.",
            "- P4.2 Go2 URDF normalization: `skipped_empty_scene_not_passed`.",
            "- P4.3 Go2 URDF import/USD smoke: `skipped_empty_scene_not_passed`.",
            "- P5 AllGaits CPG-to-IsaacLab task design: `skipped_gate_not_met`.",
            "- P6.0 official training stack smoke: `skipped_empty_scene_not_passed`.",
            "- P6.0 AllGaits-Go2 reset/step smoke: `skipped_task_not_registered`.",
            "- P6.0 AllGaits-Go2 simulated micro-training smoke: `skipped_task_not_registered`.",
            "- P6.1 small-scale RL smoke training: `not_started`, requires separate explicit approval.",
            "- P6.paper-scale training: `forbidden_current_hardware_policy`.",
            "- Performance claims: `forbidden_until_real_training_and_evaluation`.",
            "- Real robot deployment: `forbidden_until_separate_safety_plan_and_user_approval`.",
        ]
    )
    for rel in ["PLAN.md", "README.md", "REPRODUCE.md", "AGENTS.md", "LICENSE_CHECK.md"]:
        upsert(rr / rel, "Longrun P4.1.4 To P6 Update", plan_update if rel == "PLAN.md" else body)

    issue_body = "\n".join(
        [
            f"- `{now}`: `{RUN_ID}` reached empty-scene headless startup but did not close within the bounded window.",
            "- Classification: `empty_scene_headless_timeout_after_startup_needs_manual_review`.",
            "- Go2/P5/P6 were skipped by gate policy.",
            "- Next step: debug why official `create_empty.py --headless` does not exit cleanly after startup, without changing packaging/psutil unless runtime points there.",
        ]
    )
    upsert(rr / "docs/issues_log.md", "Longrun Empty Scene Timeout Issue", issue_body)
    upsert(rr / "docs/NEED_USER_INPUT.md", "Longrun Next User Decision", "\n".join(
        [
            "No immediate unknown dependency approval is requested.",
            "",
            "Recommended next decision: authorize a focused empty-scene shutdown/debug gate for `empty_scene_headless_timeout_after_startup_needs_manual_review`.",
            "",
            "Do not authorize Go2 import, P5 task registration, or P6 training until empty-scene headless is either cleanly passing or explicitly accepted by reviewer as a clean-start timeout.",
        ]
    ))

    write(wr / "reports" / "longrun_final_summary.md", "\n".join(["# Longrun Final Summary", "", body, "", p5_body(), "", p6_body()]))
    write(wr / "reports" / "p5_task_design_summary.md", "\n".join(["# P5 Task Design Summary", "", p5_body()]))
    write(wr / "reports" / "training_smoke" / "training_smoke_preflight.md", "\n".join(["# Training Smoke Preflight", "", p6_body()]))
    write(wr / "reports" / "training_smoke" / "official_training_stack_smoke_result.md", "# Official Training Stack Smoke Result\n\nSkipped: empty-scene headless did not pass and trainer backend dependencies were not installed.\n")
    write(wr / "reports" / "training_smoke" / "allgaits_go2_reset_step_smoke_result.md", "# AllGaits-Go2 Reset Step Smoke Result\n\nSkipped: task not registered and Go2 asset gate not reached.\n")
    write(wr / "reports" / "training_smoke" / "allgaits_go2_training_smoke_result.md", "# AllGaits-Go2 Training Smoke Result\n\nSkipped: task not registered; no training was run.\n")

    notes = {
        "04_Reproduction_Log/Longrun_10H_Execution_Log.md": ("Longrun 10H Execution Log", "manual_review", body),
        "03_Environment/IsaacLab_HIDAPI_Repair.md": ("IsaacLab HIDAPI Repair", "done", body),
        "03_Environment/IsaacLab_Dependency_Autogate.md": ("IsaacLab Dependency Autogate", "manual_review", body),
        "03_Environment/IsaacLab_Resolver_Conflicts.md": ("IsaacLab Resolver Conflicts", "open", doc_map["docs/isaaclab_resolver_conflicts.md"]),
        "03_Environment/IsaacLab_Empty_Scene_Headless_Test.md": ("IsaacLab Empty Scene Headless Test", "manual_review", body),
        "03_Environment/IsaacLab_Torch_Blackwell_Test.md": ("IsaacLab Torch Blackwell Test", "done", doc_map["docs/isaaclab_torch_blackwell_test.md"]),
        "04_Reproduction_Log/Go2_URDF_Normalization.md": ("Go2 URDF Normalization", "skipped", doc_map["docs/go2_urdf_normalization.md"]),
        "04_Reproduction_Log/Go2_URDF_Import_Smoke.md": ("Go2 URDF Import Smoke", "skipped", doc_map["docs/go2_urdf_import_smoke.md"]),
        "02_Method/P5_AllGaits_CPG_to_IsaacLab_Task_Design.md": ("P5 AllGaits CPG to IsaacLab Task Design", "skipped", p5_body()),
        "02_Method/Observation_Action_Reward_Port.md": ("Observation Action Reward Port", "skipped", p5_body()),
        "02_Method/Go2_Joint_Order_and_Leg_Mapping.md": ("Go2 Joint Order and Leg Mapping", "confirmed", p5_body()),
        "04_Reproduction_Log/P5_Task_Skeleton_Log.md": ("P5 Task Skeleton Log", "skipped", p5_body()),
        "04_Reproduction_Log/P6_Simulated_Training_Smoke_Log.md": ("P6 Simulated Training Smoke Log", "skipped", p6_body()),
        "03_Environment/IsaacLab_Training_Stack_Smoke.md": ("IsaacLab Training Stack Smoke", "skipped", p6_body()),
        "02_Method/AllGaits_Go2_Reset_Step_Smoke.md": ("AllGaits Go2 Reset Step Smoke", "skipped", p6_body()),
        "02_Method/AllGaits_Go2_Training_Smoke_Boundary.md": ("AllGaits Go2 Training Smoke Boundary", "skipped", p6_body()),
        "02_Method/No_Performance_Claim_Boundary.md": ("No Performance Claim Boundary", "active", doc_map["docs/p6_no_performance_claim_boundary.md"]),
        "00_Project_Index.md": ("Project Index", "updated", body),
    }
    for rel, (title, status, text) in notes.items():
        upsert_note(obs / rel, title, status, text)

    issue_name = "Issue_20260531_0228_longrun_empty_scene_timeout.md"
    upsert_note(obs / "05_Issues" / issue_name, "Longrun Empty Scene Timeout", "open", issue_body)
    print(f"wrote longrun docs at {now}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
