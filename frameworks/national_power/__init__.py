"""
National Power Measurement Framework
国力の多面的測定
"""

from .index import NationalPowerIndex
from .dimensions import (
    NationalPowerDimension,
    DEFAULT_WEIGHTS,
)

__all__ = [
    "NationalPowerIndex",
    "NationalPowerDimension",
    "DEFAULT_WEIGHTS",
]
