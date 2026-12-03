# Copyright (c) 2022-2026, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

__all__ = [
    "G1_CFG",
    "G1_MINIMAL_CFG",
    "G1_29DOF_CFG",
    "G1_INSPIRE_FTP_CFG",
]

ISAACLAB_ASSETS_EXT_DIR: str
ISAACLAB_ASSETS_DATA_DIR: str
ISAACLAB_ASSETS_METADATA: dict
__version__: str

from .robots import (
    G1_29DOF_CFG,
    G1_CFG,
    G1_INSPIRE_FTP_CFG,
    G1_MINIMAL_CFG,
)
