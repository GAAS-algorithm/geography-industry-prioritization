"""
Industry Classification Framework
GICS準拠のユニバーサル業界分類
"""

from .classifier import IndustryClassifier
from .taxonomy import (
    GICS_SECTORS,
    GICS_INDUSTRY_GROUPS,
    IndustryLevel,
)

__all__ = [
    "IndustryClassifier",
    "GICS_SECTORS",
    "GICS_INDUSTRY_GROUPS",
    "IndustryLevel",
]
