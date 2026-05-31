from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
PARENT = REPO_ROOT / "scripts" / "run_isaaclab_cpu_step_parent.py"
CHILD = REPO_ROOT / "scripts" / "run_isaaclab_cpu_step_child.py"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_parent_and_child_scripts_exist_and_parse() -> None:
    assert PARENT.exists()
    assert CHILD.exists()
    ast.parse(_text(PARENT))
    ast.parse(_text(CHILD))


def test_child_writes_step_json_before_close() -> None:
    text = _text(CHILD)
    assert "SimulationCfg(**cfg_kwargs)" in text
    assert '"device": "cpu"' in text
    assert "step_count_completed" in text
    assert "simulation_app.close()" in text
    assert text.index('writer.stage("after_step")') < text.index('simulation_app.close()')


def test_parent_uses_process_group_cleanup() -> None:
    text = _text(PARENT)
    assert "start_new_session=True" in text
    assert "os.killpg" in text
    assert "signal.SIGTERM" in text
    assert "signal.SIGKILL" in text
    assert "leftover_process_absent" in text


def test_scripts_do_not_spawn_assets_or_training() -> None:
    combined = (_text(PARENT) + "\n" + _text(CHILD)).lower()
    assert "go2" not in combined
    assert "usd" not in combined
    assert "ppo" not in combined
    assert "train" not in combined
