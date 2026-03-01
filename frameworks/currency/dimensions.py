"""
Currency Strength 測定次元の定義
REER、準備通貨、安定性を統合
"""

from enum import Enum
from typing import TypedDict


class CurrencyDimension(str, Enum):
    """通貨力測定の5次元"""
    # 実質的価値
    REER = "reer"                   # 実質実効為替レート
    PURCHASING_POWER = "purchasing_power"  # 購買力
    # 国際的地位
    RESERVE_STATUS = "reserve_status"  # 準備通貨としての地位
    TRADE_SETTLEMENT = "trade_settlement"  # 貿易決済シェア
    # 安定性
    STABILITY = "stability"           # 為替・インフレの安定性


class DimensionDefinition(TypedDict):
    """次元の定義"""
    code: str
    name_en: str
    name_ja: str
    description: str
    key_indicators: list[str]
    data_sources: list[str]


DIMENSION_DEFINITIONS: dict[CurrencyDimension, DimensionDefinition] = {
    CurrencyDimension.REER: {
        "code": "reer",
        "name_en": "Real Effective Exchange Rate",
        "name_ja": "実質実効為替レート",
        "description": "貿易相手国通貨に対する実質為替レート（物価調整済み）",
        "key_indicators": [
            "REER index (base year=100)",
            "NEER index",
            "Trade-weighted basket",
        ],
        "data_sources": ["IMF", "BIS", "World Bank"],
    },
    CurrencyDimension.PURCHASING_POWER: {
        "code": "purchasing_power",
        "name_en": "Purchasing Power",
        "name_ja": "購買力",
        "description": "PPP換算での通貨の実質価値",
        "key_indicators": [
            "PPP conversion factor",
            "Big Mac index",
            "OECD PPP",
        ],
        "data_sources": ["World Bank", "OECD", "The Economist"],
    },
    CurrencyDimension.RESERVE_STATUS: {
        "code": "reserve_status",
        "name_en": "Reserve Currency Status",
        "name_ja": "準備通貨としての地位",
        "description": "外貨準備におけるシェア、SDRバスケット",
        "key_indicators": [
            "Share of global FX reserves",
            "SDR basket weight",
            "Central bank holdings",
        ],
        "data_sources": ["IMF COFER", "BIS"],
    },
    CurrencyDimension.TRADE_SETTLEMENT: {
        "code": "trade_settlement",
        "name_en": "Trade Settlement Share",
        "name_ja": "貿易決済シェア",
        "description": "国際貿易の決済通貨としての使用度",
        "key_indicators": [
            "Trade invoicing share",
            "SWIFT message share",
            "Cross-border payments",
        ],
        "data_sources": ["BIS", "SWIFT", "ECB"],
    },
    CurrencyDimension.STABILITY: {
        "code": "stability",
        "name_en": "Stability",
        "name_ja": "安定性",
        "description": "為替変動・インフレの安定性",
        "key_indicators": [
            "Exchange rate volatility",
            "Inflation rate",
            "Interest rate credibility",
        ],
        "data_sources": ["IMF", "National central banks"],
    },
}

# デフォルト加重
DEFAULT_WEIGHTS: dict[CurrencyDimension, float] = {
    CurrencyDimension.REER: 0.25,
    CurrencyDimension.PURCHASING_POWER: 0.20,
    CurrencyDimension.RESERVE_STATUS: 0.25,
    CurrencyDimension.TRADE_SETTLEMENT: 0.15,
    CurrencyDimension.STABILITY: 0.15,
}
