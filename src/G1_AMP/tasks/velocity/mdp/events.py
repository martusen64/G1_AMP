from __future__ import annotations

import torch
import warp as wp

#from isaaclab.envs import DirectRLEnv
#from isaaclab.utils.math import quat_apply

#from .humanoid_amp_env_cfg import HumanoidAmpEnvCfg
#from .motions import MotionLoader


def _reset_idx(self, env_ids: torch.Tensor | None):
    if env_ids is None or len(env_ids) == self.num_envs:
        # Convert warp array to torch tensor if needed
        env_ids = (
            wp.to_torch(self.robot._ALL_INDICES)
            if isinstance(self.robot._ALL_INDICES, wp.array)
            else self.robot._ALL_INDICES
        )
    self.robot.reset(env_ids)
    super()._reset_idx(env_ids)

    if self.cfg.reset_strategy == "default":
        root_state, joint_pos, joint_vel = self._reset_strategy_default(env_ids)
    elif self.cfg.reset_strategy.startswith("random"):
        start = "start" in self.cfg.reset_strategy
        root_state, joint_pos, joint_vel = self._reset_strategy_random(env_ids, start)
    else:
        raise ValueError(f"Unknown reset strategy: {self.cfg.reset_strategy}")

    self.robot.write_root_link_pose_to_sim_index(root_pose=root_state[:, :7], env_ids=env_ids)
    self.robot.write_root_com_velocity_to_sim_index(root_velocity=root_state[:, 7:], env_ids=env_ids)
    self.robot.write_joint_position_to_sim_index(position=joint_pos, env_ids=env_ids)
    self.robot.write_joint_velocity_to_sim_index(velocity=joint_vel, env_ids=env_ids)
