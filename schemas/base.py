"""
共通ベーススキーマ
"""

from datetime import date
from typing import Optional
from pydantic import BaseModel, Field


class WeightedScore(BaseModel):
    """加重スコアの汎用モデル"""
    raw_value: float
    normalized_score: float = Field(ge=0, le=100)
    weight: float = Field(ge=0, le=1)
    weighted_contribution: float = 0.0


class TimeSeriesPoint(BaseModel):
    """時系列データポイント"""
    date: date
    value: float
    source: Optional[str] = None


class GeographicEntity(BaseModel):
    """地理的エンティティの基底"""
    code: str
    name: str
    name_local: Optional[str] = None
