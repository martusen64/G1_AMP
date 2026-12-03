from isaaclab.utils import configclass
from isaaclab_tasks.core.velocity.config.g1.flat_env_cfg import G1FlatEnvCfg as _RepoG1Flat


@configclass
class G1FlatEnvCfg:
    def __post_init__(self):
        super().__post_init__()

@configclass
class G1FlatEnvCfg_A(_RepoG1Flat):
    pass