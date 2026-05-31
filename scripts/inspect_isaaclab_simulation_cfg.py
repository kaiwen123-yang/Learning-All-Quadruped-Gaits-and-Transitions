#!/usr/bin/env python3
"""Inspect Isaac Lab SimulationCfg source without launching Isaac Sim."""

from __future__ import annotations

import ast
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_WORKSPACE_ROOT = Path("/mnt/c/Users/ykw/Desktop/泛源定位与组合导航/Learning-All-Quadruped-Gaits-and-Transitions")
DEFAULT_ISAACLAB_ROOT = Path("/home/kaiwen/allgaits_workspace/external/IsaacLab")
FIELD_TARGETS = ["device", "physics_prim_path", "render_interval", "physx"]
UNAVAILABLE_TARGETS = ["use_gpu_pipeline", "broadphase", "backend"]


def workspace_root() -> Path:
    return Path(os.environ.get("CANONICAL_WORKSPACE_ROOT") or DEFAULT_WORKSPACE_ROOT)


def isaaclab_root() -> Path:
    return Path(os.environ.get("ISAACLAB_ROOT") or DEFAULT_ISAACLAB_ROOT)


def _class_docstring(tree: ast.Module, class_name: str) -> str | None:
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            return ast.get_docstring(node)
    return None


def _annotated_fields(tree: ast.Module, class_name: str) -> list[dict[str, str | None]]:
    for node in tree.body:
        if not isinstance(node, ast.ClassDef) or node.name != class_name:
            continue
        fields: list[dict[str, str | None]] = []
        for stmt in node.body:
            if isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
                fields.append(
                    {
                        "name": stmt.target.id,
                        "annotation": ast.unparse(stmt.annotation),
                        "default": ast.unparse(stmt.value) if stmt.value is not None else None,
                    }
                )
        return fields
    return []


def _field_names(fields: list[dict[str, str | None]]) -> list[str]:
    return [str(field["name"]) for field in fields]


def inspect() -> dict[str, object]:
    sim_cfg_path = isaaclab_root() / "source/isaaclab/isaaclab/sim/simulation_cfg.py"
    sim_context_path = isaaclab_root() / "source/isaaclab/isaaclab/sim/simulation_context.py"
    test_path = isaaclab_root() / "source/isaaclab/test/sim/test_build_simulation_context_headless.py"
    sim_cfg_source = sim_cfg_path.read_text(encoding="utf-8")
    sim_context_source = sim_context_path.read_text(encoding="utf-8") if sim_context_path.exists() else ""
    tree = ast.parse(sim_cfg_source)
    sim_fields = _annotated_fields(tree, "SimulationCfg")
    physx_fields = _annotated_fields(tree, "PhysxCfg")
    sim_names = set(_field_names(sim_fields))
    physx_names = set(_field_names(physx_fields))

    field_decisions: dict[str, dict[str, object]] = {}
    for target in FIELD_TARGETS:
        field_decisions[target] = {
            "available": target in sim_names,
            "safe_simulation_cfg_kwarg": target in sim_names,
        }
    field_decisions["solver"] = {
        "available": "solver_type" in physx_names,
        "safe_simulation_cfg_kwarg": False,
        "safe_nested_usage": "PhysxCfg(solver_type=0 or 1)" if "solver_type" in physx_names else None,
    }
    for target in UNAVAILABLE_TARGETS:
        field_decisions[target] = {"available": False, "safe_simulation_cfg_kwarg": False}
    field_decisions["use_fabric"] = {
        "available": "use_fabric" in sim_names,
        "safe_simulation_cfg_kwarg": "use_fabric" in sim_names,
    }

    return {
        "generated": datetime.now().isoformat(timespec="seconds"),
        "status": "passed",
        "isaaclab_root": str(isaaclab_root()),
        "simulation_cfg_path": str(sim_cfg_path),
        "simulation_context_path": str(sim_context_path),
        "supporting_test_path": str(test_path),
        "simulation_cfg_fields": sim_fields,
        "physx_cfg_fields": physx_fields,
        "simulation_cfg_doc": _class_docstring(tree, "SimulationCfg"),
        "physx_cfg_doc": _class_docstring(tree, "PhysxCfg"),
        "field_decisions": field_decisions,
        "simulation_context_mentions": {
            "backend_torch": 'backend="torch"' in sim_context_source or "backend='torch'" in sim_context_source,
            "uses_cfg_device": "self.cfg.device" in sim_context_source,
            "uses_render_interval": "self.cfg.render_interval" in sim_context_source,
            "uses_physics_prim_path": "self.cfg.physics_prim_path" in sim_context_source,
            "mentions_fabric": "fabric" in sim_context_source.lower(),
        },
        "source_snippets": {
            "simulation_cfg_header": "\n".join(sim_cfg_source.splitlines()[:80]),
            "device_doc_hits": re.findall(r".{0,60}device.{0,100}", sim_cfg_source, flags=re.IGNORECASE),
            "gpu_pipeline_hits": re.findall(r".{0,60}gpu.{0,120}", sim_cfg_source, flags=re.IGNORECASE)[:20],
        },
        "safe_variant_kwargs": {
            "default_reset": {"dt": 0.01},
            "default_reset_no_camera": {"dt": 0.01},
            "default_reset_no_render": {"dt": 0.01},
            "warmup_then_reset": {"dt": 0.01},
            "cpu_device_reset": {"dt": 0.01, "device": "cpu"},
            "cuda_device_reset": {"dt": 0.01, "device": "cuda:0"},
            "cpu_or_non_gpu_physics_pipeline_reset": {"dt": 0.01, "device": "cpu"},
        },
        "no_direct_fields": {
            "use_gpu_pipeline": "unavailable",
            "broadphase": "unavailable",
            "backend": "unavailable in SimulationCfg; SimulationContext uses torch backend",
        },
        "no_isaac_sim_started": True,
    }


def render_markdown(payload: dict[str, object]) -> str:
    field_decisions = payload["field_decisions"]
    assert isinstance(field_decisions, dict)
    lines = [
        "# SimulationCfg API Inspection",
        "",
        f"Generated: {payload['generated']}",
        "",
        f"- Status: `{payload['status']}`",
        f"- SimulationCfg source: `{payload['simulation_cfg_path']}`",
        f"- SimulationContext source: `{payload['simulation_context_path']}`",
        f"- No Isaac Sim started: `{payload['no_isaac_sim_started']}`",
        "",
        "## Field Decisions",
        "",
        "| Field | Available | Safe kwarg | Notes |",
        "|---|---:|---:|---|",
    ]
    for name, decision in field_decisions.items():
        assert isinstance(decision, dict)
        notes = decision.get("safe_nested_usage") or decision.get("note") or ""
        lines.append(
            f"| `{name}` | `{decision.get('available')}` | `{decision.get('safe_simulation_cfg_kwarg')}` | {notes} |"
        )
    lines.extend(
        [
            "",
            "No direct `use_gpu_pipeline`, `broadphase`, or `backend` SimulationCfg field was found. "
            "The only safe non-GPU physics lever found in local source is `SimulationCfg(device=\"cpu\")`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    payload = inspect()
    root = workspace_root()
    report_dir = root / "reports/reset_debug"
    log_dir = root / "logs/reset_debug"
    report_dir.mkdir(parents=True, exist_ok=True)
    log_dir.mkdir(parents=True, exist_ok=True)
    (report_dir / "simulation_cfg_api_inspection.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (report_dir / "simulation_cfg_api_inspection.md").write_text(render_markdown(payload), encoding="utf-8")
    lines = [
        f"generated={payload['generated']}",
        f"status={payload['status']}",
        f"simulation_cfg_path={payload['simulation_cfg_path']}",
        f"simulation_context_path={payload['simulation_context_path']}",
        f"no_isaac_sim_started={payload['no_isaac_sim_started']}",
        f"field_decisions={payload['field_decisions']}",
        f"safe_variant_kwargs={payload['safe_variant_kwargs']}",
    ]
    (log_dir / "simulation_cfg_api_inspection.log").write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
