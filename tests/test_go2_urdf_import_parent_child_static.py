from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PARENT = REPO_ROOT / "scripts" / "run_go2_urdf_import_parent.py"
CHILD = REPO_ROOT / "scripts" / "run_go2_urdf_import_child.py"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_parent_and_child_scripts_exist_and_parse() -> None:
    assert PARENT.exists()
    assert CHILD.exists()
    ast.parse(_text(PARENT))
    ast.parse(_text(CHILD))


def test_child_uses_official_converter_and_cpu_context() -> None:
    text = _text(CHILD)
    assert "UrdfConverter" in text
    assert "UrdfConverterCfg" in text
    assert 'SimulationCfg(dt=args.dt, device="cpu")' in text
    assert "UsdFileCfg" in text
    assert "child_json_written_before_close" in text
    assert text.index('writer.stage("after_step")') < text.index("simulation_app.close()")


def test_child_has_required_stage_markers() -> None:
    text = _text(CHILD)
    for stage in (
        "before_app_launcher",
        "after_app_launcher",
        "before_sim_context",
        "after_sim_context",
        "before_urdf_import",
        "after_urdf_import",
        "before_asset_spawn",
        "after_asset_spawn",
        "before_reset",
        "after_reset",
        "before_step",
        "after_step",
        "before_close",
        "after_close",
    ):
        assert stage in text


def test_parent_uses_process_group_cleanup() -> None:
    text = _text(PARENT)
    assert "start_new_session=True" in text
    assert "os.killpg" in text
    assert "signal.SIGTERM" in text
    assert "signal.SIGKILL" in text
    assert "leftover_process_absent" in text


def test_scripts_do_not_include_forbidden_runtime_paths() -> None:
    combined = (_text(PARENT) + "\n" + _text(CHILD)).lower()
    assert "ppo" not in combined
    assert "rl_games" not in combined
    assert "real_robot" not in combined
    assert "record_video" not in combined
