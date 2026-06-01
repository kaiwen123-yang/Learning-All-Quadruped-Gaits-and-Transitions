"""Trainer-compatible AllGaits-Go2 task metadata.

This package-level import stays Isaac-free. Runtime env/cfg modules are loaded
only by Isaac Lab after AppLauncher has started.
"""

from .registration import (
    TRAINER_ENV_REGISTRATION,
    build_trainer_registration_payload,
    register_allgaits_go2_trainer_env,
)
from .rsl_rl_config import RSL_RL_SMOKE_CONFIG_METADATA, build_rsl_rl_config_payload

__all__ = [
    "TRAINER_ENV_REGISTRATION",
    "RSL_RL_SMOKE_CONFIG_METADATA",
    "build_trainer_registration_payload",
    "build_rsl_rl_config_payload",
    "register_allgaits_go2_trainer_env",
]
