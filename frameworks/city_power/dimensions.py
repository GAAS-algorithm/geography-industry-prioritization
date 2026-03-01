"""
City Power 測定次元の定義
GaWC的接続性と経済・イノベーションを統合
"""

from enum import Enum
from typing import TypedDict


class CityPowerDimension(str, Enum):
    """都市力測定の6次元"""
    # グローバル接続性
    CONNECTIVITY = "connectivity"     # 世界都市ネットワークでの接続性
    # 経済
    ECONOMIC_OUTPUT = "economic_output"  # 都市GDP・経済規模
    # 人的資本
    TALENT = "talent"                 # 人材・大学・研究機関
    # イノベーション
    INNOVATION = "innovation"         # スタートアップ・特許・VC
    # インフラ
    INFRASTRUCTURE = "infrastructure"  # 交通・デジタル・生活基盤
    # 生活・魅力
    LIVABILITY = "livability"         # 生活の質・居住性


class DimensionDefinition(TypedDict):
    """次元の定義"""
    code: str
    name_en: str
    name_ja: str
    description: str
    key_indicators: list[str]
    data_sources: list[str]


DIMENSION_DEFINITIONS: dict[CityPowerDimension, DimensionDefinition] = {
    CityPowerDimension.CONNECTIVITY: {
        "code": "connectivity",
        "name_en": "Global Connectivity",
        "name_ja": "グローバル接続性",
        "description": "高度生産者サービス（金融・法務・コンサル等）を通じた世界都市ネットワークでの位置",
        "key_indicators": [
            "GaWC connectivity score",
            "HQ count (Fortune 500, etc.)",
            "Advanced producer services presence",
        ],
        "data_sources": ["GaWC", "KPMG", "Fortune"],
    },
    CityPowerDimension.ECONOMIC_OUTPUT: {
        "code": "economic_output",
        "name_en": "Economic Output",
        "name_ja": "経済規模",
        "description": "都市圏GDP、成長率、産業集積",
        "key_indicators": [
            "Metro GDP",
            "GDP growth rate",
            "Industry concentration",
        ],
        "data_sources": ["Brookings", "Oxford Economics", "National statistics"],
    },
    CityPowerDimension.TALENT: {
        "code": "talent",
        "name_en": "Talent & Human Capital",
        "name_ja": "人材・人的資本",
        "description": "大学ランキング、研究機関、スキル労働力",
        "key_indicators": [
            "Top university count",
            "R&D employment",
            "Skilled labor pool size",
        ],
        "data_sources": ["QS", "THE", "OECD"],
    },
    CityPowerDimension.INNOVATION: {
        "code": "innovation",
        "name_en": "Innovation Ecosystem",
        "name_ja": "イノベーションエコシステム",
        "description": "スタートアップ、VC、ユニコーン、特許",
        "key_indicators": [
            "Unicorn count",
            "VC funding",
            "Patent applications",
        ],
        "data_sources": ["CB Insights", "Crunchbase", "WIPO"],
    },
    CityPowerDimension.INFRASTRUCTURE: {
        "code": "infrastructure",
        "name_en": "Infrastructure",
        "name_ja": "インフラ",
        "description": "交通、デジタル、空港・港湾の接続性",
        "key_indicators": [
            "Airport connectivity",
            "Digital infrastructure",
            "Public transport",
        ],
        "data_sources": ["IATA", "ITU", "UITP"],
    },
    CityPowerDimension.LIVABILITY: {
        "code": "livability",
        "name_en": "Livability",
        "name_ja": "居住性・生活の質",
        "description": "生活コスト、安全、環境、文化",
        "key_indicators": [
            "Cost of living index",
            "Safety index",
            "Environmental quality",
        ],
        "data_sources": ["Mercer", "EIU", "Numbeo"],
    },
}

# デフォルト加重（事業立地では接続性・経済・イノベーションを重視）
DEFAULT_WEIGHTS: dict[CityPowerDimension, float] = {
    CityPowerDimension.CONNECTIVITY: 0.25,
    CityPowerDimension.ECONOMIC_OUTPUT: 0.25,
    CityPowerDimension.TALENT: 0.15,
    CityPowerDimension.INNOVATION: 0.20,
    CityPowerDimension.INFRASTRUCTURE: 0.10,
    CityPowerDimension.LIVABILITY: 0.05,
}
