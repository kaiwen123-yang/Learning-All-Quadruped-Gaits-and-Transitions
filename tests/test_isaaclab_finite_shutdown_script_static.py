from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "test_isaaclab_empty_scene_finite_shutdown.py"


def test_finite_shutdown_script_exists_and_parses() -> None:
    assert SCRIPT.exists()
    ast.parse(SCRIPT.read_text(encoding="utf-8"))


def test_finite_shutdown_script_contains_required_isaac_lab_flow() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    assert "AppLauncher" in text
    assert "add_app_launcher_args" in text
    assert "SimulationCfg" in text
    assert "SimulationContext" in text
    assert "simulation_app.close()" in text
    assert "for step_index in range(args.num_steps)" in text

    launch_index = text.index("app_launcher = AppLauncher(args)")
    sim_import_index = text.index("from isaaclab.sim import SimulationCfg, SimulationContext")
    assert launch_index < sim_import_index


def test_finite_shutdown_script_contains_result_fields() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    for snippet in [
        "--num_steps",
        "--dt",
        "--render",
        "--output-json",
        "json.dumps",
        "reset_success",
        "step_count_completed",
        "close_called",
    ]:
        assert snippet in text


def test_finite_shutdown_script_avoids_unbounded_or_asset_paths() -> None:
    text = SCRIPT.read_text(encoding="utf-8")
    forbidden = [
        "while simulation_app.is_running()",
        "PPO",
        "go2",
        "URDF",
        "Articulation",
    ]
    for snippet in forbidden:
        assert snippet not in text
