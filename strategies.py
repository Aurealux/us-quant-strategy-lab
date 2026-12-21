"""Core scoring helpers. Paper-trading / research only; no live orders."""
from __future__ import annotations

MASTERS = ['乔治·索罗斯', '斯坦利·德鲁肯米勒', '保罗·都铎·琼斯', '瑞·达利欧', '朱利安·罗伯逊', '布鲁斯·柯夫纳', '路易斯·培根', '艾伦·霍华德', '迈克尔·普拉特', '吉姆·罗杰斯']
UNIVERSE = ['SPY', 'QQQ', 'IWM', 'TLT', 'GLD', 'USO', 'UUP', 'XLK', 'XLF', 'XLE']
RULES = ['顺宏观趋势，不逆势硬扛', '价格在 200 日均线上方才做多', '动量强时加仓，趋势破坏时退出', '单笔风险固定上限', '先回测，再模拟交易']


def moving_average(values: list[float], window: int) -> float:
    if window <= 0:
        raise ValueError("window must be positive")
    sample = values[-window:]
    return sum(sample) / len(sample)


def momentum(values: list[float], lookback: int = 20) -> float:
    if len(values) <= lookback or values[-lookback - 1] == 0:
        return 0.0
    return values[-1] / values[-lookback - 1] - 1.0


def trend_score(**kwargs: float) -> float:
    """Return a simple 0-100 research score from named factors.

    Unknown factors are ignored so beginners can add data gradually.
    Positive factors raise the score; risk factors lower it.
    """
    positive = ["roe", "fcf_yield", "moat", "growth", "trend", "carry", "liquidity"]
    negative = ["debt", "peg", "volatility", "drawdown"]
    score = 50.0
    for key in positive:
        score += float(kwargs.get(key, 0.0))
    for key in negative:
        score -= float(kwargs.get(key, 0.0))
    return max(0.0, min(100.0, score))


def position_size(capital: float, risk_pct: float, stop_distance_pct: float) -> float:
    """Risk-based position size. Example: risk 1% with a 5% stop."""
    if capital <= 0 or risk_pct <= 0 or stop_distance_pct <= 0:
        return 0.0
    return capital * risk_pct / stop_distance_pct
