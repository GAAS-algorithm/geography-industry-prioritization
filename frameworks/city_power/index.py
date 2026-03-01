"""
City Power Index
都市力の統合スコア計算
"""

from typing import Optional
from pydantic import BaseModel, Field

from .dimensions import (
    CityPowerDimension,
    DEFAULT_WEIGHTS,
    DIMENSION_DEFINITIONS,
)


class DimensionScore(BaseModel):
    """次元別スコア"""
    dimension: CityPowerDimension
    raw_value: float
    normalized_score: float = Field(ge=0, le=100)
    weight: float = Field(ge=0, le=1)
    weighted_contribution: float = 0.0


class CityPowerResult(BaseModel):
    """都市力測定結果"""
    city_id: str
    city_name: str
    country_code: str
    composite_score: float = Field(ge=0, le=100)
    dimension_scores: list[DimensionScore]
    weights_used: dict[str, float]


class CityPowerIndex:
    """
    都市力指数計算器
    6次元の加重平均で複合スコアを算出
    GaWC的接続性と経済・イノベーションを統合
    """

    def __init__(
        self,
        weights: Optional[dict[CityPowerDimension, float]] = None,
    ) -> None:
        self.weights = weights or DEFAULT_WEIGHTS
        self._validate_weights()

    def _validate_weights(self) -> None:
        total = sum(self.weights.values())
        if abs(total - 1.0) > 0.01:
            raise ValueError(f"Weights must sum to 1.0, got {total}")

    def calculate(
        self,
        city_id: str,
        city_name: str = "",
        country_code: str = "",
        dimension_values: Optional[dict[CityPowerDimension, float]] = None,
    ) -> CityPowerResult:
        """
        都市力スコアを計算

        Args:
            city_id: 都市識別子 (e.g. Tokyo, London, NYC)
            city_name: 都市名（オプション）
            country_code: 所在国コード（オプション）
            dimension_values: 各次元の正規化値 (0-100)
                             Noneの場合はプレースホルダー結果を返す

        Returns:
            CityPowerResult
        """
        if dimension_values is None:
            dimension_values = {
                dim: 50.0 for dim in CityPowerDimension
            }

        dimension_scores: list[DimensionScore] = []
        composite = 0.0

        for dim in CityPowerDimension:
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

        return CityPowerResult(
            city_id=city_id,
            city_name=city_name or city_id,
            country_code=country_code or "",
            composite_score=round(composite, 2),
            dimension_scores=dimension_scores,
            weights_used={d.value: w for d, w in self.weights.items()},
        )

    def get_dimension_definitions(self) -> dict:
        """測定次元の定義一覧"""
        return {k.value: v for k, v in DIMENSION_DEFINITIONS.items()}
