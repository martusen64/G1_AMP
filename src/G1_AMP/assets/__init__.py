# Copyright (c) 2022-2026, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Paths and configurations for project-owned assets."""

import importlib.metadata
import os
from pathlib import Path

G1_AMP_ASSETS_DIR = Path(__file__).resolve().parent / "data"
"""Path to project-owned asset data."""

try:
    __version__ = importlib.metadata.version("isaaclab_assets")
except importlib.metadata.PackageNotFoundError:
    __version__ = "0.0.0"

from isaaclab.utils.module import lazy_export

lazy_export()
