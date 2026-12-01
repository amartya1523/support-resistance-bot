"""Find support and resistance levels from price data.

The idea in 3 steps:
1. Swing points - a "swing low" is a day whose Low is the lowest of the days
   around it; a "swing high" is a day whose High is the highest around it.
2. Grouping - swing points that are very close in price are merged into one
   level, because the market usually reacts in a zone, not at an exact price.
3. Strength - a level touched more times is treated as stronger.
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class Level:
    price: float
    touches: int
    kind: str  # "support" or "resistance"


def find_swing_points(df: pd.DataFrame, window: int = 5):
    """Return two lists of prices: swing lows and swing highs.

    window: number of days checked on each side. Bigger window = fewer,
    more important swing points.
    """
    lows, highs = [], []
    low = df["Low"].to_numpy()
    high = df["High"].to_numpy()

    for i in range(window, len(df) - window):
        left_right = slice(i - window, i + window + 1)
        if low[i] == low[left_right].min():
            lows.append(float(low[i]))
        if high[i] == high[left_right].max():
            highs.append(float(high[i]))

    return lows, highs


def group_levels(prices, tolerance_pct: float = 1.0):
    """Merge prices that are within tolerance_pct % of each other.

    Returns a list of (average_price, count) pairs.
    """
    groups = []
    for p in sorted(prices):
        if groups and abs(p - groups[-1][-1]) / groups[-1][-1] * 100 <= tolerance_pct:
            groups[-1].append(p)
        else:
            groups.append([p])
    return [(sum(g) / len(g), len(g)) for g in groups]


def find_levels(df: pd.DataFrame, window: int = 5, tolerance_pct: float = 1.0, top: int = 3):
    """Find the strongest support levels (below price) and resistance levels (above price).

    Returns (supports, resistances), each a list of Level sorted by strength.
    """
    current = float(df["Close"].iloc[-1])
    lows, highs = find_swing_points(df, window)
    grouped = group_levels(lows + highs, tolerance_pct)

    supports, resistances = [], []
    for price, touches in grouped:
        if price < current:
            supports.append(Level(round(price, 2), touches, "support"))
        else:
            resistances.append(Level(round(price, 2), touches, "resistance"))

    # Strongest first; if two levels have equal touches, the closer one wins.
    supports.sort(key=lambda lv: (-lv.touches, current - lv.price))
    resistances.sort(key=lambda lv: (-lv.touches, lv.price - current))
    return supports[:top], resistances[:top]
