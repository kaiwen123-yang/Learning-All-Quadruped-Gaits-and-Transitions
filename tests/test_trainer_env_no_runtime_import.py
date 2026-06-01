import importlib
import sys


def test_static_trainer_modules_do_not_import_isaac_or_rsl_rl():
    modules = [
        "allgaits.isaaclab_port.trainer_env",
        "allgaits.isaaclab_port.trainer_env.registration",
        "allgaits.isaaclab_port.trainer_env.rsl_rl_config",
        "allgaits.isaaclab_port.trainer_env.runtime_wrapper",
    ]
    for name in modules:
        importlib.import_module(name)

    forbidden = {"isaaclab", "isaacsim", "omni", "rsl_rl", "isaaclab_rl"}
    assert forbidden.isdisjoint(sys.modules)

