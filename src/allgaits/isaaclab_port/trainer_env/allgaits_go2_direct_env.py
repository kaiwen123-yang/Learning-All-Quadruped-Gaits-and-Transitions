"""DirectRLEnv wrapper for the AllGaits-Go2 trainer-compatible smoke task."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import torch

import isaaclab.sim as sim_utils
from isaaclab.assets import Articulation
from isaaclab.envs import DirectRLEnv
from isaaclab.sim.spawners.from_files import GroundPlaneCfg, spawn_ground_plane

from allgaits.isaaclab_port.action_interface import clip_action_to_spec, nominal_action
from allgaits.isaaclab_port.joint_order import GO2_CONTROL_JOINT_ORDER
from allgaits.isaaclab_port.kinematics import load_go2_kinematic_model
from allgaits.isaaclab_port.rl_action_adapter import action_to_safe_joint_command
from allgaits.isaaclab_port.rl_observation import build_smoke_observation
from allgaits.isaaclab_port.rl_reward import compute_smoke_reward
from allgaits.isaaclab_port.rl_termination import TerminationResult, check_smoke_termination
from allgaits.isaaclab_port.safety_limits import joint_limits_by_name, nominal_pose_control_order

from .allgaits_go2_direct_env_cfg import AllGaitsGo2DirectEnvCfg


class AllGaitsGo2DirectEnv(DirectRLEnv):
    """A minimal Isaac Lab DirectRLEnv for trainer-compatible reset/step smoke.

    The action remains the AllGaits paper interface `a=[mu, omega] in R^8`.
    Rewards and terminations are smoke-only safety checks, not paper metrics.
    """

    cfg: AllGaitsGo2DirectEnvCfg

    def __init__(self, cfg: AllGaitsGo2DirectEnvCfg, render_mode: str | None = None, **kwargs):
        super().__init__(cfg, render_mode, **kwargs)
        if self.num_envs != 1:
            raise ValueError("P6.4.1 trainer smoke is limited to num_envs=1")
        if self.device != "cpu":
            raise ValueError("P6.4.1 trainer smoke requires SimulationCfg(device='cpu')")

        self._joint_ids, self._joint_names = self.robot.find_joints(list(GO2_CONTROL_JOINT_ORDER), preserve_order=True)
        if list(self._joint_names) != list(GO2_CONTROL_JOINT_ORDER):
            raise RuntimeError(f"Go2 joint order mismatch: {self._joint_names}")

        self._model = load_go2_kinematic_model()
        self._joint_limits = joint_limits_by_name(self._model)
        self._joint_lower = [self._joint_limits[name].lower for name in GO2_CONTROL_JOINT_ORDER]
        self._joint_upper = [self._joint_limits[name].upper for name in GO2_CONTROL_JOINT_ORDER]
        self._neutral_pose = np.asarray(nominal_pose_control_order(), dtype=float)
        self._last_action_np = nominal_action(mu=1.2, omega_hz=2.0)
        self._last_q_cmd_np = self._neutral_pose.copy()
        self._joint_position_target = torch.tensor(
            [self._last_q_cmd_np], dtype=torch.float32, device=self.device
        )
        self._command_path_failed = False
        self._asset_reset_failed = False
        self._command_applied = False
        self._last_reward_result = None
        self._last_termination_result = TerminationResult(False, False, ())

    def _setup_scene(self):
        self.robot = Articulation(self.cfg.robot_cfg)
        spawn_ground_plane(prim_path="/World/ground", cfg=GroundPlaneCfg())
        self.scene.clone_environments(copy_from_source=False)
        if self.device == "cpu":
            self.scene.filter_collisions(global_prim_paths=[])
        self.scene.articulations["go2"] = self.robot
        light_cfg = sim_utils.DomeLightCfg(intensity=2000.0, color=(0.75, 0.75, 0.75))
        light_cfg.func("/World/Light", light_cfg)

    def _pre_physics_step(self, actions: torch.Tensor) -> None:
        if actions.shape != (self.num_envs, 8):
            raise ValueError("AllGaits-Go2 action must have shape (num_envs, 8)")
        raw_action_np = actions.detach().cpu().numpy()[0].astype(float)
        action_np = clip_action_to_spec(raw_action_np)
        self._last_action_np = action_np
        command = action_to_safe_joint_command(
            self.cfg.default_gait,
            action_np,
            model=self._model,
            max_runtime_delta_rad=float(self.cfg.max_runtime_delta_rad),
        )
        self._command_path_failed = not command.command_path_success
        if self._command_path_failed:
            self._last_q_cmd_np = self._neutral_pose.copy()
        else:
            self._last_q_cmd_np = np.asarray(command.q_cmd_control_order, dtype=float)
        self._joint_position_target = torch.tensor(
            [self._last_q_cmd_np], dtype=torch.float32, device=self.device
        )
        self.extras["allgaits_command"] = {
            "command_path_success": bool(command.command_path_success),
            "action_clipped_to_spec": bool(np.any(raw_action_np != action_np)),
            "runtime_max_delta_rad": float(command.runtime_max_delta_rad),
            "blend_alpha": float(command.blend_alpha),
            "gait": self.cfg.default_gait,
            "messages": list(command.messages),
        }

    def _apply_action(self) -> None:
        self.robot.set_joint_position_target(self._joint_position_target, joint_ids=self._joint_ids)
        self._command_applied = True

    def _get_observations(self) -> dict[str, torch.Tensor]:
        q_actual, dq_actual = self._actual_state()
        obs_np = build_smoke_observation(
            q=q_actual,
            dq=dq_actual,
            last_action=self._last_action_np,
            gait_id=2.0,
        )
        obs = torch.tensor(obs_np, dtype=torch.float32, device=self.device).unsqueeze(0)
        return {"policy": obs}

    def _get_rewards(self) -> torch.Tensor:
        q_actual, _dq_actual = self._actual_state()
        reward = compute_smoke_reward(
            action=self._last_action_np,
            q_actual=q_actual,
            q_cmd=self._last_q_cmd_np,
            joint_lower=self._joint_lower,
            joint_upper=self._joint_upper,
            step_count=int(self.episode_length_buf[0].item()),
            previous_step_count=max(int(self.episode_length_buf[0].item()) - 1, 0),
            reset_success=not self._asset_reset_failed,
            command_applied=self._command_applied,
        )
        self._last_reward_result = reward
        self.extras["allgaits_reward"] = reward.to_dict()
        return torch.tensor([reward.reward], dtype=torch.float32, device=self.device)

    def _get_dones(self) -> tuple[torch.Tensor, torch.Tensor]:
        q_actual, dq_actual = self._actual_state()
        termination = check_smoke_termination(
            step_count=int(self.episode_length_buf[0].item()),
            max_episode_steps=self.max_episode_length,
            action=self._last_action_np,
            q_actual=q_actual,
            dq_actual=dq_actual,
            q_cmd=self._last_q_cmd_np,
            reward=0.0,
            joint_lower=self._joint_lower,
            joint_upper=self._joint_upper,
            command_path_failed=self._command_path_failed,
            asset_reset_failed=self._asset_reset_failed,
        )
        self._last_termination_result = termination
        self.extras["allgaits_termination"] = termination.to_dict()
        terminated = torch.tensor([termination.terminated], dtype=torch.bool, device=self.device)
        time_out = self.episode_length_buf >= self.max_episode_length - 1
        return terminated, time_out

    def _reset_idx(self, env_ids: Sequence[int] | None):
        if env_ids is None:
            env_ids = self.robot._ALL_INDICES
        super()._reset_idx(env_ids)
        self._asset_reset_failed = False
        self._command_path_failed = False
        self._command_applied = False
        self._last_action_np = nominal_action(mu=1.2, omega_hz=2.0)
        self._last_q_cmd_np = self._neutral_pose.copy()

        joint_pos = self.robot.data.default_joint_pos[env_ids]
        joint_vel = self.robot.data.default_joint_vel[env_ids]
        default_root_state = self.robot.data.default_root_state[env_ids]
        default_root_state[:, :3] += self.scene.env_origins[env_ids]

        self.robot.write_root_pose_to_sim(default_root_state[:, :7], env_ids)
        self.robot.write_root_velocity_to_sim(default_root_state[:, 7:], env_ids)
        self.robot.write_joint_state_to_sim(joint_pos, joint_vel, None, env_ids)

    def _actual_state(self) -> tuple[list[float], list[float]]:
        q = self.robot.data.joint_pos[0, self._joint_ids].detach().cpu().numpy().reshape(-1)
        dq = self.robot.data.joint_vel[0, self._joint_ids].detach().cpu().numpy().reshape(-1)
        return [float(v) for v in q.tolist()], [float(v) for v in dq.tolist()]
