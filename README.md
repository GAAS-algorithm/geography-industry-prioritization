# Geography-Industry Prioritization Framework

地球に降り立った者が、偶然の出生地に流されず、秩序ある意思決定を行うためのユニバーサルな測定フレームワーク。

## 概要

本フレームワークは以下の4つの測定体系を提供する：

1. **Industry Classification** — 業界のユニバーサル分類
2. **National Power** — 国力の多面的測定
3. **Currency Strength** — 通貨力の測定
4. **City Power** — 都市力の測定

## 設計原則

- **ユニバーサル**: 国・地域を超えて比較可能
- **再現可能**: データソースと計算方法を明示
- **拡張可能**: 新規指標の追加が容易
- **散逸に抗する**: 偶然ではなく意図的な優先順位付けを支援

## パレートの法則とスコープ

- **観測範囲**: Top 10 — 国・産業・都市・通貨それぞれ Top 10 まで観測
- **進出優先度**: Top 3 — 意思決定・資本投下の焦点

## ワークフロー

```
観測(Top10/Top3) → 選択(最小作用・最大成果) → 資本投下 → 接続成功デバッグ
```

詳細は [PRINCIPLES.md](PRINCIPLES.md) を参照。

## ディレクトリ構成

```
geography-industry-prioritization/
├── config/                # 定数（TOP_OBSERVATION=10, TOP_PRIORITY=3）
├── frameworks/
│   ├── industry/          # 業界分類フレームワーク
│   ├── national_power/    # 国力測定フレームワーク
│   ├── currency/          # 通貨力測定フレームワーク
│   └── city_power/        # 都市力測定フレームワーク
├── schemas/               # 共通データスキーマ
├── selection.py           # 最小作用・最大成果の選択ロジック
├── PRINCIPLES.md          # 設計原則・ワークフロー
├── data_sources.md        # データソース一覧
└── requirements.txt
```

## クイックスタート

```bash
pip install -r requirements.txt
python examples/usage.py
```

```python
import sys
sys.path.insert(0, ".")  # プロジェクトルートから実行する場合

from frameworks.industry import IndustryClassifier
from frameworks.national_power import NationalPowerIndex
from frameworks.currency import CurrencyStrengthIndex
from frameworks.city_power import CityPowerIndex

# 業界分類
classifier = IndustryClassifier()
sector = classifier.get_sector("Software")

# 国力スコア
npi = NationalPowerIndex()
result = npi.calculate(country_code="JPN")

# 通貨力
csi = CurrencyStrengthIndex()
result = csi.calculate(currency_code="JPY")

# 都市力
cpi = CityPowerIndex()
result = cpi.calculate(city_id="Tokyo")
```

## ライセンス

GNU GPL v3
