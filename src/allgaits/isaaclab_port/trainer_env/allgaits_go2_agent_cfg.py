"""RSL-RL runner config skeleton for the AllGaits-Go2 trainer smoke task.

This module imports Isaac Lab RL config classes, so it is intended for the
trainer/config-discovery environment, not normal unit-test imports.
"""

from isaaclab.utils import configclass
from isaaclab_rl.rsl_rl import RslRlOnPolicyRunnerCfg, RslRlPpoActorCriticCfg, RslRlPpoAlgorithmCfg


@configclass
class AllGaitsGo2PPORunnerCfg(RslRlOnPolicyRunnerCfg):
    """No-training P6.4.1 RSL-RL config skeleton."""

    device = "cpu"
    num_steps_per_env = 8
    max_iterations = 1
    save_interval = 1000000
    experiment_name = "allgaits_go2_trainer_compatible_smoke"
    logger = "tensorboard"
    resume = False
    clip_actions = None
    obs_groups = {"policy": ["policy"], "critic": ["policy"]}
    policy = RslRlPpoActorCriticCfg(
        init_noise_std=1.0,
        actor_obs_normalization=False,
        critic_obs_normalization=False,
        actor_hidden_dims=[32, 32],
        critic_hidden_dims=[32, 32],
        activation="elu",
    )
    algorithm = RslRlPpoAlgorithmCfg(
        value_loss_coef=1.0,
        use_clipped_value_loss=True,
        clip_param=0.2,
        entropy_coef=0.0,
        num_learning_epochs=1,
        num_mini_batches=1,
        learning_rate=1.0e-4,
        schedule="fixed",
        gamma=0.99,
        lam=0.95,
        desired_kl=0.01,
        max_grad_norm=1.0,
    )
