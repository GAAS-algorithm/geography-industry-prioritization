"""
GICS (Global Industry Classification Standard) 準拠の業界分類タクソノミー
MSCI/S&P Dow Jones Indices の標準に基づくユニバーサル分類

参照: https://www.msci.com/our-solutions/indexes/gics
"""

from enum import Enum
from typing import Optional, TypedDict


class IndustryLevel(str, Enum):
    """業界分類の階層レベル"""
    SECTOR = "sector"           # 10セクター
    INDUSTRY_GROUP = "industry_group"  # 24業界グループ
    INDUSTRY = "industry"       # 67業界
    SUB_INDUSTRY = "sub_industry"  # 156サブ業界


class IndustryNode(TypedDict):
    """業界ノードの構造"""
    code: str
    name_en: str
    name_ja: str
    parent_code: Optional[str]
    level: IndustryLevel


# GICS 10セクター (2024)
GICS_SECTORS: dict[str, IndustryNode] = {
    "10": {
        "code": "10",
        "name_en": "Energy",
        "name_ja": "エネルギー",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "15": {
        "code": "15",
        "name_en": "Materials",
        "name_ja": "素材",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "20": {
        "code": "20",
        "name_en": "Industrials",
        "name_ja": "資本財・サービス",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "25": {
        "code": "25",
        "name_en": "Consumer Discretionary",
        "name_ja": "一般消費財・サービス",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "30": {
        "code": "30",
        "name_en": "Consumer Staples",
        "name_ja": "生活必需品",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "35": {
        "code": "35",
        "name_en": "Health Care",
        "name_ja": "ヘルスケア",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "40": {
        "code": "40",
        "name_en": "Financials",
        "name_ja": "金融",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "45": {
        "code": "45",
        "name_en": "Information Technology",
        "name_ja": "情報技術",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "50": {
        "code": "50",
        "name_en": "Communication Services",
        "name_ja": "コミュニケーションサービス",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "55": {
        "code": "55",
        "name_en": "Utilities",
        "name_ja": "公益事業",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
    "60": {
        "code": "60",
        "name_en": "Real Estate",
        "name_ja": "不動産",
        "parent_code": None,
        "level": IndustryLevel.SECTOR,
    },
}

# GICS 24業界グループ (主要なもの)
GICS_INDUSTRY_GROUPS: dict[str, IndustryNode] = {
    "1010": {"code": "1010", "name_en": "Energy", "name_ja": "エネルギー",
             "parent_code": "10", "level": IndustryLevel.INDUSTRY_GROUP},
    "1510": {"code": "1510", "name_en": "Materials", "name_ja": "素材",
             "parent_code": "15", "level": IndustryLevel.INDUSTRY_GROUP},
    "2010": {"code": "2010", "name_en": "Capital Goods", "name_ja": "資本財",
             "parent_code": "20", "level": IndustryLevel.INDUSTRY_GROUP},
    "2020": {"code": "2020", "name_en": "Commercial & Professional Services",
             "name_ja": "商業・専門サービス", "parent_code": "20",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "2030": {"code": "2030", "name_en": "Transportation", "name_ja": "運輸",
             "parent_code": "20", "level": IndustryLevel.INDUSTRY_GROUP},
    "2510": {"code": "2510", "name_en": "Automobiles & Components",
             "name_ja": "自動車・部品", "parent_code": "25",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "2520": {"code": "2520", "name_en": "Consumer Durables & Apparel",
             "name_ja": "耐久消費財・アパレル", "parent_code": "25",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "2530": {"code": "2530", "name_en": "Consumer Services",
             "name_ja": "消費者サービス", "parent_code": "25",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "2550": {"code": "2550", "name_en": "Retailing", "name_ja": "小売",
             "parent_code": "25", "level": IndustryLevel.INDUSTRY_GROUP},
    "3010": {"code": "3010", "name_en": "Food & Staples Retailing",
             "name_ja": "食品・生活必需品小売", "parent_code": "30",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "3020": {"code": "3020", "name_en": "Food, Beverage & Tobacco",
             "name_ja": "食品・飲料・タバコ", "parent_code": "30",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "3030": {"code": "3030", "name_en": "Household & Personal Products",
             "name_ja": "家庭用品・パーソナル用品", "parent_code": "30",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "3510": {"code": "3510", "name_en": "Health Care Equipment & Services",
             "name_ja": "医療機器・サービス", "parent_code": "35",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "3520": {"code": "3520", "name_en": "Pharmaceuticals, Biotechnology & Life Sciences",
             "name_ja": "医薬品・バイオ・ライフサイエンス", "parent_code": "35",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "4010": {"code": "4010", "name_en": "Banks", "name_ja": "銀行",
             "parent_code": "40", "level": IndustryLevel.INDUSTRY_GROUP},
    "4020": {"code": "4020", "name_en": "Diversified Financials",
             "name_ja": "多様化金融", "parent_code": "40",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "4030": {"code": "4030", "name_en": "Insurance", "name_ja": "保険",
             "parent_code": "40", "level": IndustryLevel.INDUSTRY_GROUP},
    "4510": {"code": "4510", "name_en": "Software & Services",
             "name_ja": "ソフトウェア・サービス", "parent_code": "45",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "4520": {"code": "4520", "name_en": "Technology Hardware & Equipment",
             "name_ja": "技術ハードウェア・機器", "parent_code": "45",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "4530": {"code": "4530", "name_en": "Semiconductors & Semiconductor Equipment",
             "name_ja": "半導体・半導体装置", "parent_code": "45",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "5010": {"code": "5010", "name_en": "Telecommunication Services",
             "name_ja": "通信サービス", "parent_code": "50",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "5020": {"code": "5020", "name_en": "Media & Entertainment",
             "name_ja": "メディア・エンターテインメント", "parent_code": "50",
             "level": IndustryLevel.INDUSTRY_GROUP},
    "5510": {"code": "5510", "name_en": "Utilities", "name_ja": "公益事業",
             "parent_code": "55", "level": IndustryLevel.INDUSTRY_GROUP},
    "6010": {"code": "6010", "name_en": "Real Estate", "name_ja": "不動産",
             "parent_code": "60", "level": IndustryLevel.INDUSTRY_GROUP},
}

# ISIC Rev.4 とのマッピング (主要セクター対応)
ISIC_TO_GICS_MAPPING: dict[str, str] = {
    "A": "30",   # Agriculture -> Consumer Staples
    "B": "10",   # Mining -> Energy
    "C": "20",   # Manufacturing -> Industrials/Materials
    "D": "55",   # Electricity -> Utilities
    "E": "10",   # Water -> Utilities
    "F": "60",   # Construction -> Real Estate
    "G": "25",   # Wholesale/Retail -> Consumer
    "H": "20",   # Transport -> Industrials
    "I": "50",   # Accommodation -> Consumer
    "J": "45",   # Information -> IT
    "K": "40",   # Financial -> Financials
    "L": "60",   # Real estate -> Real Estate
    "M": "20",   # Professional -> Industrials
    "N": "20",   # Administrative -> Industrials
    "O": "30",   # Public admin -> N/A
    "P": "35",   # Education -> Health Care adjacent
    "Q": "35",   # Human health -> Health Care
    "R": "25",   # Arts -> Consumer Discretionary
    "S": "30",   # Other service -> Consumer
}
