import ast
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
TRAINER_ENV_DIR = REPO_ROOT / "src" / "allgaits" / "isaaclab_port" / "trainer_env"


def _source_tree(name: str) -> ast.Module:
    return ast.parse((TRAINER_ENV_DIR / name).read_text(encoding="utf-8"))


def test_direct_env_cfg_source_matches_safe_smoke_limits():
    source = (TRAINER_ENV_DIR / "allgaits_go2_direct_env_cfg.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    class_names = {node.name for node in tree.body if isinstance(node, ast.ClassDef)}
    assert "AllGaitsGo2DirectEnvCfg" in class_names
    assert "DirectRLEnvCfg" in source
    assert "SimulationCfg(dt=0.01, render_interval=decimation, device=\"cpu\")" in source
    assert "num_envs=1" in source
    assert "action_space = RL_ENV_SPEC.action_dim" in source
    assert "observation_space = RL_ENV_SPEC.observation_dim" in source
    assert "UsdFileCfg" in source


def test_direct_env_source_defines_required_direct_rl_methods():
    source = (TRAINER_ENV_DIR / "allgaits_go2_direct_env.py").read_text(encoding="utf-8")
    tree = _source_tree("allgaits_go2_direct_env.py")
    classes = {node.name: node for node in tree.body if isinstance(node, ast.ClassDef)}
    env_class = classes["AllGaitsGo2DirectEnv"]
    methods = {node.name for node in env_class.body if isinstance(node, ast.FunctionDef)}
    assert {
        "_setup_scene",
        "_pre_physics_step",
        "_apply_action",
        "_get_observations",
        "_get_rewards",
        "_get_dones",
        "_reset_idx",
    }.issubset(methods)
    assert "action_to_safe_joint_command" in source
    assert "set_joint_position_target" in source
    assert "max_runtime_delta_rad" in source
    assert "num_envs != 1" in source
    assert "device != \"cpu\"" in source

