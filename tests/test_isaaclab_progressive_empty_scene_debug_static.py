from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "test_isaaclab_progressive_empty_scene_debug.py"


def _script_text() -> str:
    return SCRIPT.read_text(encoding="utf-8")


def test_progressive_debug_script_exists_and_parses() -> None:
    assert SCRIPT.exists()
    ast.parse(_script_text())


def test_progressive_debug_script_contains_required_runtime_boundaries() -> None:
    text = _script_text()
    for snippet in [
        "AppLauncher",
        "AppLauncher.add_app_launcher_args",
        "SimulationContext",
        "write_partial_result",
        "faulthandler",
        "simulation_app.close",
        "--output-json",
    ]:
        assert snippet in text


def test_progressive_debug_script_contains_all_modes() -> None:
    text = _script_text()
    for mode in [
        "app_launcher_only",
        "sim_context_only",
        "reset_only",
        "one_step",
        "twenty_step",
    ]:
        assert mode in text


def test_progressive_debug_script_contains_stage_markers() -> None:
    text = _script_text()
    for stage in [
        "before_app_launcher",
        "after_app_launcher",
        "before_sim_imports",
        "after_sim_imports",
        "before_sim_context",
        "after_sim_context",
        "before_reset",
        "after_reset",
        "before_step",
        "after_step",
        "before_close",
        "after_close",
        "exception",
        "finally_entered",
        "finally_close_called",
    ]:
        assert stage in text


def test_progressive_debug_script_imports_sim_context_after_app_launcher() -> None:
    text = _script_text()
    app_launcher_index = text.index("simulation_app = app_launcher.app")
    sim_import_index = text.index("from isaaclab.sim import SimulationCfg, SimulationContext")
    assert app_launcher_index < sim_import_index
