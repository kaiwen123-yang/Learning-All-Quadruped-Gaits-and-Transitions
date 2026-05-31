from __future__ import annotations

import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "scripts" / "test_isaaclab_reset_variants.py"


def _text() -> str:
    return SCRIPT.read_text(encoding="utf-8")


def test_reset_variant_script_supports_cpu_step_confirmation() -> None:
    assert SCRIPT.exists()
    ast.parse(_text())

    text = _text()
    for snippet in [
        "cpu_device_reset",
        "num_steps",
        "step_count_completed",
        "close_called",
        "close_returned",
        "output-json",
        "SimulationCfg",
        "device",
        "cpu",
    ]:
        assert snippet in text


def test_cpu_variant_uses_explicit_cpu_device() -> None:
    text = _text()
    assert '"device": "cpu"' in text
    assert "SimulationCfg(**cfg_kwargs)" in text


def test_step_markers_are_written_before_close() -> None:
    text = _text()
    after_step_index = text.index('"after_step"')
    before_close_index = text.index('"before_close"')
    assert after_step_index < before_close_index
