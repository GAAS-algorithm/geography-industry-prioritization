"""
Geography-Industry Prioritization Framework 使用例
"""

import sys
from pathlib import Path

# プロジェクトルートをパスに追加
sys.path.insert(0, str(Path(__file__).parent.parent))

from frameworks.industry import IndustryClassifier
from frameworks.national_power import NationalPowerIndex
from frameworks.currency import CurrencyStrengthIndex
from frameworks.city_power import CityPowerIndex


def main() -> None:
    # 1. 業界分類
    print("=== Industry Classification ===")
    classifier = IndustryClassifier()
    sector = classifier.get_sector("Software")
    if sector:
        print(f"Software -> {sector['name_en']} ({sector['code']})")
    print("Sectors:", [s["name"] for s in classifier.list_sectors()])

    # 2. 国力
    print("\n=== National Power ===")
    npi = NationalPowerIndex()
    result = npi.calculate(country_code="JPN", country_name="Japan")
    print(f"Japan composite: {result.composite_score}")

    # 3. 通貨力
    print("\n=== Currency Strength ===")
    csi = CurrencyStrengthIndex()
    result = csi.calculate(currency_code="USD", country_code="USA")
    print(f"USD composite: {result.composite_score}")

    # 4. 都市力
    print("\n=== City Power ===")
    cpi = CityPowerIndex()
    result = cpi.calculate(city_id="Tokyo", country_code="JPN")
    print(f"Tokyo composite: {result.composite_score}")


if __name__ == "__main__":
    main()
