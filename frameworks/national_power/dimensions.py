"""
National Power 測定次元の定義
ハードパワー・ソフトパワー・潜在力を統合
"""

from enum import Enum
from typing import TypedDict


class NationalPowerDimension(str, Enum):
    """国力測定の6次元"""
    # ハードパワー
    ECONOMIC = "economic"           # 経済力
    MILITARY = "military"           # 軍事力
    # ソフトパワー
    DIPLOMATIC = "diplomatic"       # 外交力
    CULTURAL = "cultural"           # 文化・影響力
    # 潜在力
    INNOVATION = "innovation"       # イノベーション・技術
    HUMAN_CAPITAL = "human_capital" # 人的資本


class DimensionDefinition(TypedDict):
    """次元の定義"""
    code: str
    name_en: str
    name_ja: str
    description: str
    key_indicators: list[str]
    data_sources: list[str]


DIMENSION_DEFINITIONS: dict[NationalPowerDimension, DimensionDefinition] = {
    NationalPowerDimension.ECONOMIC: {
        "code": "economic",
        "name_en": "Economic Power",
        "name_ja": "経済力",
        "description": "GDP、貿易、対外投資、通貨の国際的地位",
        "key_indicators": [
            "GDP (nominal, PPP)",
            "GDP per capita",
            "Trade balance",
            "FDI flows",
            "Reserve currency share",
        ],
        "data_sources": ["World Bank", "IMF", "UNCTAD"],
    },
    NationalPowerDimension.MILITARY: {
        "code": "military",
        "name_en": "Military Power",
        "name_ja": "軍事力",
        "description": "軍事支出、装備、核戦力、プロジェクション能力",
        "key_indicators": [
            "Military expenditure",
            "Active personnel",
            "Nuclear arsenal",
            "Force projection capability",
        ],
        "data_sources": ["SIPRI", "IISS Military Balance"],
    },
    NationalPowerDimension.DIPLOMATIC: {
        "code": "diplomatic",
        "name_en": "Diplomatic Power",
        "name_ja": "外交力",
        "description": "国際機関での影響力、同盟、制裁能力",
        "key_indicators": [
            "UN voting alignment",
            "Alliance membership",
            "Embassy network",
            "Treaty participation",
        ],
        "data_sources": ["Lowy Institute", "GSPI"],
    },
    NationalPowerDimension.CULTURAL: {
        "code": "cultural",
        "name_en": "Cultural Influence",
        "name_ja": "文化・影響力",
        "description": "文化輸出、メディア、教育の国際的吸引力",
        "key_indicators": [
            "Cultural exports",
            "International students",
            "Tourism arrivals",
            "Media reach",
        ],
        "data_sources": ["UNESCO", "Soft Power Index"],
    },
    NationalPowerDimension.INNOVATION: {
        "code": "innovation",
        "name_en": "Innovation & Technology",
        "name_ja": "イノベーション・技術",
        "description": "R&D、特許、スタートアップ、デジタル化",
        "key_indicators": [
            "R&D expenditure",
            "Patent applications",
            "Unicorn count",
            "Digital competitiveness",
        ],
        "data_sources": ["WIPO", "WEF", "Global Innovation Index"],
    },
    NationalPowerDimension.HUMAN_CAPITAL: {
        "code": "human_capital",
        "name_en": "Human Capital",
        "name_ja": "人的資本",
        "description": "教育、健康、労働力の質と量",
        "key_indicators": [
            "HDI",
            "Education index",
            "Labor force size",
            "Skills index",
        ],
        "data_sources": ["UNDP", "World Bank", "WEF"],
    },
}

# デフォルト加重（事業立地の文脈では経済・イノベーションを重視）
DEFAULT_WEIGHTS: dict[NationalPowerDimension, float] = {
    NationalPowerDimension.ECONOMIC: 0.25,
    NationalPowerDimension.MILITARY: 0.10,
    NationalPowerDimension.DIPLOMATIC: 0.15,
    NationalPowerDimension.CULTURAL: 0.10,
    NationalPowerDimension.INNOVATION: 0.25,
    NationalPowerDimension.HUMAN_CAPITAL: 0.15,
}
