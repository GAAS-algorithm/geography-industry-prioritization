"""
選択ロジック: 最小作用・最大成果
レバレッジが最も高い組み合わせを選択
"""

from typing import Optional
from config.constants import TOP_OBSERVATION, TOP_PRIORITY


def calculate_leverage_score(
    expected_outcome: float,
    required_action: float,
) -> float:
    """
    レバレッジスコア = 成果 / 作用
    最小作用・最大成果の指標。値が大きいほど高レバレッジ。

    Args:
        expected_outcome: 期待成果（純利益、リターン等）
        required_action: 必要作用（コスト、時間、複雑さ等）

    Returns:
        レバレッジスコア（0除算時は0）
    """
    if required_action <= 0:
        return 0.0
    return expected_outcome / required_action


def select_top_by_leverage(
    candidates: list[dict],
    outcome_key: str,
    action_key: str,
    n: int = TOP_PRIORITY,
) -> list[dict]:
    """
    候補リストからレバレッジ上位で選択

    Args:
        candidates: 候補辞書のリスト（outcome_key, action_key を含む）
        outcome_key: 成果のキー
        action_key: 作用のキー
        n: 選択数（デフォルト: TOP_PRIORITY=3）

    Returns:
        レバレッジ上位 n 件
    """
    scored = []
    for c in candidates:
        outcome = c.get(outcome_key, 0.0)
        action = c.get(action_key, 1.0)  # 0除算回避
        leverage = calculate_leverage_score(outcome, action)
        scored.append({**c, "_leverage": leverage})
    scored.sort(key=lambda x: x["_leverage"], reverse=True)
    return scored[:n]


def connection_debug(
    deployed: bool,
    indicator_returned: bool,
    threshold_period_days: Optional[int] = None,
) -> dict:
    """
    接続成功可否のデバッグ結果

    Args:
        deployed: 資本投下済みか
        indicator_returned: 純利益・指標が返ったか
        threshold_period_days: 判定閾値（日数、オプション）

    Returns:
        デバッグ結果
    """
    success = deployed and indicator_returned
    return {
        "connection_success": success,
        "deployed": deployed,
        "indicator_returned": indicator_returned,
        "threshold_days": threshold_period_days,
    }
