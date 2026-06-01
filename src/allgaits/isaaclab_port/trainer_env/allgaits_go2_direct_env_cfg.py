"""DirectRLEnv config for the AllGaits-Go2 trainer-compatible smoke task.

This runtime module imports Isaac Lab and should only be loaded inside an
Isaac Lab child process after AppLauncher has started.
"""

from __future__ import annotations

import os

import isaaclab.sim as sim_utils
from isaaclab.actuators import DCMotorCfg
from isaaclab.assets import ArticulationCfg
from isaaclab.envs import DirectRLEnvCfg
from isaaclab.scene import InteractiveSceneCfg
from isaaclab.sim import SimulationCfg
from isaaclab.utils import configclass

from allgaits.isaaclab_port.rl_env_spec import RL_ENV_SPEC


DEFAULT_GO2_USD_PATH = (
    "/home/kaiwen/allgaits_workspace/external/assets/go2_urdf/usd/go2_description_normalized_imported.usd"
)


def get_go2_usd_path() -> str:
    return os.environ.get("ALLGAITS_GO2_USD_PATH") or os.environ.get("GO2_USD_PATH") or DEFAULT_GO2_USD_PATH


@configclass
class AllGaitsGo2DirectEnvCfg(DirectRLEnvCfg):
    """CPU-only, one-env DirectRLEnv smoke config."""

    decimation = 1
    episode_length_s = 0.2
    action_space = RL_ENV_SPEC.action_dim
    observation_space = RL_ENV_SPEC.observation_dim
    state_space = 0
    seed = 42
    max_runtime_delta_rad = 0.03
    default_gait = RL_ENV_SPEC.default_gait

    sim: SimulationCfg = SimulationCfg(dt=0.01, render_interval=decimation, device="cpu")

    robot_cfg: ArticulationCfg = ArticulationCfg(
        prim_path="/World/envs/env_.*/Go2",
        spawn=sim_utils.UsdFileCfg(usd_path=get_go2_usd_path()),
        init_state=ArticulationCfg.InitialStateCfg(
            pos=(0.0, 0.0, 0.4),
            joint_pos={".*_hip_joint": 0.0, ".*_thigh_joint": 0.8, ".*_calf_joint": -1.5},
            joint_vel={".*": 0.0},
        ),
        soft_joint_pos_limit_factor=0.9,
        actuators={
            "base_legs": DCMotorCfg(
                joint_names_expr=[".*_hip_joint", ".*_thigh_joint", ".*_calf_joint"],
                effort_limit=23.5,
                saturation_effort=23.5,
                velocity_limit=30.0,
                stiffness=25.0,
                damping=0.5,
                friction=0.0,
            )
        },
    )

    scene: InteractiveSceneCfg = InteractiveSceneCfg(
        num_envs=1,
        env_spacing=2.0,
        replicate_physics=True,
        clone_in_fabric=True,
    )
