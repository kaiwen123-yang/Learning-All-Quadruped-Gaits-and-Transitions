from pathlib import Path


def test_isaaclab_gate_scripts_exist():
    root = Path(__file__).resolve().parents[1]
    for relative in [
        "scripts/test_isaaclab_import.py",
        "scripts/test_isaaclab_torch_cuda_smoke.py",
        "scripts/test_go2_urdf_normalization.py",
        "scripts/test_go2_urdf_import_smoke.py",
    ]:
        path = root / relative
        assert path.is_file()
        text = path.read_text(encoding="utf-8")
        assert 'if __name__ == "__main__"' in text


def test_isaaclab_empty_scene_reference_is_documented():
    root = Path(__file__).resolve().parents[1]
    plan = root / "docs" / "isaaclab_engineering_port_plan.md"
    if plan.exists():
        assert "create_empty.py" in plan.read_text(encoding="utf-8")
