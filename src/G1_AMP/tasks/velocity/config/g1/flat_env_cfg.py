from isaaclab.utils import configclass
from isaaclab_tasks.core.velocity.config.g1.flat_env_cfg import G1FlatEnvCfg as _RepoG1Flat
from isaaclab_tasks.core.velocity.config.g1.flat_env_cfg import G1Rewards as _RepoG1Rewards


@configclass
class G1FlatEnvCfg:
    def __post_init__(self):
        super().__post_init__()

@configclass
class G1FlatEnvCfg_A(_RepoG1Flat):
    pass

@configclass
class G1Rewards_NoStyle(_RepoG1Rewards):
    feet_air_time = None
    feet_slide = None
    joint_deviation_hip = None
    joint_deviation_arms = None
    joint_deviation_torso = None
    joint_deviation_fingers = None

@configclass
class G1FlatEnvCfg_B(_RepoG1Flat):
    rewards : G1Rewards_NoStyle