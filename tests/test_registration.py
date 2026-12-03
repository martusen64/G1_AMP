import importlib

import gymnasium as gym

import G1_AMP.tasks  # noqa: F401


def test_task_registrations():
    spec = gym.spec("Isaac-Velocity-Flat-AMP-G1")
    module, cls = spec.kwargs["env_cfg_entry_point"].split(":")
    assert hasattr(importlib.import_module(module), cls)