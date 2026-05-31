from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "test_isaaclab_reset_variants.py"


def _text() -> str:
    return SCRIPT.read_text(encoding="utf-8")


def test_reset_variant_script_exists_and_parses() -> None:
    assert SCRIPT.exists()
    ast.parse(_text())


def test_reset_variant_script_contains_required_primitives() -> None:
    text = _text()
    for snippet in [
        "AppLauncher",
        "AppLauncher.add_app_launcher_args",
        "SimulationContext",
        "write_partial_result",
        "faulthandler",
        "simulation_app.close",
    ]:
        assert snippet in text


def test_reset_variant_script_contains_variants() -> None:
    text = _text()
    for variant in [
        "default_reset",
        "default_reset_no_camera",
        "default_reset_no_render",
        "warmup_then_reset",
        "cpu_device_reset",
        "cuda_device_reset",
        "cpu_or_non_gpu_physics_pipeline_reset",
    ]:
        assert variant in text


def test_reset_variant_script_contains_stage_markers() -> None:
    text = _text()
    for stage in [
        "before_app_launcher",
        "after_app_launcher",
        "before_sim_imports",
        "after_sim_imports",
        "before_cfg",
        "after_cfg",
        "before_sim_context",
        "after_sim_context",
        "before_warmup",
        "after_warmup",
        "before_camera",
        "after_camera",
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


def test_reset_variant_script_imports_sim_context_after_app_launcher() -> None:
    text = _text()
    app_launcher_index = text.index("simulation_app = app_launcher.app")
    sim_import_index = text.index("from isaaclab.sim import SimulationCfg, SimulationContext")
    assert app_launcher_index < sim_import_index
