"""
Industry Classifier
業界の検索・分類・マッピング
"""

from typing import Optional
from .taxonomy import (
    GICS_SECTORS,
    GICS_INDUSTRY_GROUPS,
    ISIC_TO_GICS_MAPPING,
    IndustryLevel,
    IndustryNode,
)


class IndustryClassifier:
    """
    ユニバーサル業界分類器
    GICS準拠、ISICとの相互変換対応
    """

    def __init__(self) -> None:
        self._build_lookup()

    def _build_lookup(self) -> None:
        """検索用インデックスを構築"""
        self._by_name_en: dict[str, IndustryNode] = {}
        self._by_name_ja: dict[str, IndustryNode] = {}
        for node in list(GICS_SECTORS.values()) + list(GICS_INDUSTRY_GROUPS.values()):
            self._by_name_en[node["name_en"].lower()] = node
            self._by_name_ja[node["name_ja"]] = node

    def get_sector(self, query: str) -> Optional[IndustryNode]:
        """
        クエリからセクターを取得
        query: 業界名（英語/日本語）、GICSコード
        """
        query_lower = query.strip().lower()
        # コード検索
        if query in GICS_SECTORS:
            return GICS_SECTORS[query]
        # 名前検索
        if query_lower in self._by_name_en:
            return self._by_name_en[query_lower]
        if query in self._by_name_ja:
            return self._by_name_ja[query]
        # 部分一致
        for name, node in self._by_name_en.items():
            if query_lower in name:
                return node
        return None

    def get_industry_group(self, sector_code: str) -> list[IndustryNode]:
        """セクターに属する業界グループ一覧"""
        return [
            node for node in GICS_INDUSTRY_GROUPS.values()
            if node["parent_code"] == sector_code
        ]

    def isic_to_gics(self, isic_section: str) -> Optional[str]:
        """
        ISIC Rev.4 セクションコードをGICSセクターコードに変換
        ISIC: A-U の1文字
        """
        return ISIC_TO_GICS_MAPPING.get(isic_section.upper())

    def list_sectors(self, lang: str = "en") -> list[dict]:
        """全セクター一覧"""
        result = []
        for code, node in sorted(GICS_SECTORS.items()):
            result.append({
                "code": code,
                "name": node["name_en"] if lang == "en" else node["name_ja"],
            })
        return result
