"""
National Power Index
国力の統合スコア計算
"""

from typing import Optional
from pydantic import BaseModel, Field

from .dimensions import (
    NationalPowerDimension,
    DEFAULT_WEIGHTS,
    DIMENSION_DEFINITIONS,
)


class DimensionScore(BaseModel):
    """次元別スコア"""
    dimension: NationalPowerDimension
    raw_value: float
    normalized_score: float = Field(ge=0, le=100)
    weight: float = Field(ge=0, le=1)
    weighted_contribution: float = 0.0


class NationalPowerResult(BaseModel):
    """国力測定結果"""
    country_code: str
    country_name: str
    composite_score: float = Field(ge=0, le=100)
    dimension_scores: list[DimensionScore]
    weights_used: dict[str, float]


class NationalPowerIndex:
    """
    国力指数計算器
    6次元の加重平均で複合スコアを算出
    """

    def __init__(
        self,
        weights: Optional[dict[NationalPowerDimension, float]] = None,
    ) -> None:
        self.weights = weights or DEFAULT_WEIGHTS
        self._validate_weights()

    def _validate_weights(self) -> None:
        total = sum(self.weights.values())
        if abs(total - 1.0) > 0.01:
            raise ValueError(f"Weights must sum to 1.0, got {total}")

    def calculate(
        self,
        country_code: str,
        country_name: str = "",
        dimension_values: Optional[dict[NationalPowerDimension, float]] = None,
    ) -> NationalPowerResult:
        """
        国力スコアを計算

        Args:
            country_code: ISO 3166-1 alpha-3 (e.g. JPN, USA)
            country_name: 国名（オプション）
            dimension_values: 各次元の生値 (0-100 で正規化済みを想定)
                             Noneの場合はプレースホルダー結果を返す

        Returns:
            NationalPowerResult
        """
        if dimension_values is None:
            # プレースホルダー: 実際のデータ取得は別モジュールで
            dimension_values = {
                dim: 50.0  # デフォルト中間値
                for dim in NationalPowerDimension
            }

        dimension_scores: list[DimensionScore] = []
        composite = 0.0

        for dim in NationalPowerDimension:
            raw = dimension_values.get(dim, 0.0)
            normalized = min(100, max(0, raw))
            weight = self.weights.get(dim, 0.0)
            contribution = normalized * weight

            dimension_scores.append(DimensionScore(
                dimension=dim,
                raw_value=raw,
                normalized_score=normalized,
                weight=weight,
                weighted_contribution=contribution,
            ))
            composite += contribution

        return NationalPowerResult(
            country_code=country_code,
            country_name=country_name or country_code,
            composite_score=round(composite, 2),
            dimension_scores=dimension_scores,
            weights_used={d.value: w for d, w in self.weights.items()},
        )

    def get_dimension_definitions(self) -> dict:
        """測定次元の定義一覧"""
        return {k.value: v for k, v in DIMENSION_DEFINITIONS.items()}
