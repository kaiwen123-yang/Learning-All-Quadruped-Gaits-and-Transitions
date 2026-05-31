#!/usr/bin/env python3
"""Child process for the CPU-only Go2 URDF import smoke."""

from __future__ import annotations

import argparse
from datetime import datetime
import faulthandler
import json
import os
from pathlib import Path
import time
import xml.etree.ElementTree as ET
from typing import Any


class ResultWriter:
    def __init__(self, output_json: Path) -> None:
        self.output_json = output_json
        self.started = time.monotonic()
        self.payload: dict[str, Any] = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "importer_api": "isaaclab.sim.converters.UrdfConverter",
            "normalized_urdf_path": None,
            "mesh_check": {"mesh_count": 0, "missing_meshes": [], "movable_joint_count": 0},
            "usd_conversion_attempted": False,
            "usd_conversion_success": False,
            "usd_path": None,
            "asset_spawn_attempted": False,
            "asset_spawn_success": False,
            "reset_attempted": False,
            "reset_success": False,
            "step_attempted": False,
            "step_count_completed": 0,
            "child_json_written_before_close": False,
            "close_called": False,
            "close_returned": False,
            "exception_type": None,
            "exception_message": None,
            "stage_markers": [],
            "last_stage": "process_start",
            "elapsed_sec": 0.0,
        }

    def write(self) -> None:
        self.payload["elapsed_sec"] = round(time.monotonic() - self.started, 3)
        self.output_json.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.output_json.with_name(f".{self.output_json.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(self.payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        tmp.replace(self.output_json)

    def update(self, **values: Any) -> None:
        self.payload.update(values)
        self.write()

    def stage(self, stage: str, status: str = "entered") -> None:
        marker = {
            "stage": stage,
            "status": status,
            "elapsed_sec": round(time.monotonic() - self.started, 3),
            "timestamp": datetime.now().isoformat(timespec="seconds"),
        }
        self.payload["stage_markers"].append(marker)
        self.payload["last_stage"] = stage
        self.write()
        print(f"[go2_import_child] [STAGE] {stage} {status} elapsed={marker['elapsed_sec']}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--normalized-urdf", type=Path, required=True)
    parser.add_argument("--usd-dir", type=Path, required=True)
    parser.add_argument("--results-dir", type=Path, required=True)
    parser.add_argument("--num-steps", type=int, default=1)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--heartbeat-sec", type=float, default=10.0)
    return parser


def audit_urdf_meshes(urdf_path: Path) -> dict[str, Any]:
    root = ET.parse(urdf_path).getroot()
    missing_meshes: list[str] = []
    mesh_paths: list[str] = []
    for mesh in root.findall(".//mesh"):
        filename = mesh.attrib.get("filename", "")
        if not filename:
            continue
        mesh_paths.append(filename)
        if filename.startswith("package://"):
            missing_meshes.append(filename)
        else:
            resolved = Path(filename)
            if not resolved.is_absolute():
                resolved = urdf_path.parent / resolved
            if not resolved.exists():
                missing_meshes.append(filename)
    movable = [
        joint.attrib.get("name", "")
        for joint in root.findall(".//joint")
        if joint.attrib.get("type") not in {None, "fixed"}
    ]
    return {
        "mesh_count": len(mesh_paths),
        "missing_meshes": missing_meshes,
        "movable_joint_count": len([name for name in movable if name]),
        "movable_joints": movable,
    }


def main() -> int:
    faulthandler.enable(all_threads=True)
    parser = build_parser()
    from isaaclab.app import AppLauncher

    AppLauncher.add_app_launcher_args(parser)
    args = parser.parse_args()
    args.num_steps = max(0, min(args.num_steps, 5))

    writer = ResultWriter(args.output_json)
    writer.update(
        normalized_urdf_path=str(args.normalized_urdf),
        requested_num_steps=args.num_steps,
        dt=args.dt,
        usd_dir=str(args.usd_dir),
        results_dir=str(args.results_dir),
    )

    simulation_app = None
    try:
        writer.stage("before_app_launcher")
        app_launcher = AppLauncher(args)
        simulation_app = app_launcher.app
        writer.stage("after_app_launcher")

        if not args.normalized_urdf.exists():
            raise FileNotFoundError(f"Normalized URDF not found: {args.normalized_urdf}")
        mesh_check = audit_urdf_meshes(args.normalized_urdf)
        writer.update(mesh_check=mesh_check)
        if mesh_check["missing_meshes"]:
            raise FileNotFoundError(f"Missing URDF meshes: {mesh_check['missing_meshes']}")

        writer.stage("before_sim_context")
        import isaaclab.sim as sim_utils
        from isaaclab.sim import SimulationCfg, SimulationContext
        from isaaclab.sim.converters import UrdfConverter, UrdfConverterCfg

        sim = SimulationContext(SimulationCfg(dt=args.dt, device="cpu"))
        writer.stage("after_sim_context")

        args.usd_dir.mkdir(parents=True, exist_ok=True)
        usd_file_name = "go2_description_normalized_imported.usd"
        writer.stage("before_urdf_import")
        writer.update(usd_conversion_attempted=True)
        converter_cfg = UrdfConverterCfg(
            asset_path=str(args.normalized_urdf),
            usd_dir=str(args.usd_dir),
            usd_file_name=usd_file_name,
            fix_base=False,
            merge_fixed_joints=False,
            force_usd_conversion=True,
            joint_drive=UrdfConverterCfg.JointDriveCfg(
                gains=UrdfConverterCfg.JointDriveCfg.PDGainsCfg(stiffness=100.0, damping=1.0),
                target_type="position",
            ),
        )
        converter = UrdfConverter(converter_cfg)
        usd_path = Path(converter.usd_path)
        writer.update(usd_conversion_success=usd_path.exists(), usd_path=str(usd_path))
        writer.stage("after_urdf_import")
        if not usd_path.exists():
            raise FileNotFoundError(f"URDF conversion did not create USD: {usd_path}")

        writer.stage("before_asset_spawn")
        writer.update(asset_spawn_attempted=True)
        spawn_cfg = sim_utils.UsdFileCfg(usd_path=str(usd_path))
        prim = spawn_cfg.func("/World/Go2", spawn_cfg)
        asset_spawn_success = bool(prim.IsValid() and sim.stage.GetPrimAtPath("/World/Go2").IsValid())
        writer.update(asset_spawn_success=asset_spawn_success, spawned_prim_path="/World/Go2")
        writer.stage("after_asset_spawn")
        if not asset_spawn_success:
            raise RuntimeError("USD spawn returned an invalid Go2 prim")

        writer.stage("before_reset")
        writer.update(reset_attempted=True)
        sim.reset()
        writer.update(reset_success=True)
        writer.stage("after_reset")

        writer.stage("before_step")
        writer.update(step_attempted=args.num_steps > 0)
        completed = 0
        for _ in range(args.num_steps):
            sim.step(render=False)
            completed += 1
            writer.update(step_count_completed=completed)
        writer.stage("after_step")
        writer.update(child_json_written_before_close=True)

        writer.stage("before_close")
        if simulation_app is not None:
            writer.update(close_called=True)
            simulation_app.close()
            writer.update(close_returned=True)
        writer.stage("after_close")
        return 0
    except Exception as exc:  # pragma: no cover - runtime diagnostics only
        writer.update(exception_type=type(exc).__name__, exception_message=str(exc))
        writer.stage("exception")
        raise


if __name__ == "__main__":
    raise SystemExit(main())
