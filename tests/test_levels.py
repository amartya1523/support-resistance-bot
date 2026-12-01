import pandas as pd

from sr_bot.levels import find_levels, find_swing_points, group_levels
from sr_bot.signals import check_breakout, check_price
from sr_bot.levels import Level


def make_df(prices):
    s = pd.Series(prices, dtype=float)
    return pd.DataFrame({"Open": s, "High": s + 1, "Low": s - 1, "Close": s})


# A price that bounces between ~100 (floor) and ~120 (ceiling) three times.
WAVE = [110, 105, 101, 100, 102, 108, 115, 119, 120, 118, 112,
        106, 101, 100, 103, 109, 116, 119, 120, 117, 111, 105,
        101, 100, 104, 110, 116, 119, 120, 118, 113, 110]


def test_swing_points_found():
    lows, highs = find_swing_points(make_df(WAVE), window=3)
    assert lows and all(p == 99 for p in lows)
    assert highs and all(p == 121 for p in highs)


def test_group_levels_merges_close_prices():
    groups = group_levels([100, 100.5, 99.8, 150], tolerance_pct=1.0)
    assert len(groups) == 2
    assert groups[0][1] == 3


def test_find_levels_support_and_resistance():
    supports, resistances = find_levels(make_df(WAVE), window=3)
    assert supports[0].price == 99 and supports[0].touches == 3
    assert resistances[0].price == 121 and resistances[0].touches == 3


def test_check_price_near_support():
    msgs = check_price(100.5, [Level(100, 3, "support")], [Level(120, 2, "resistance")])
    assert msgs[0].startswith("NEAR SUPPORT")


def test_check_price_no_signal():
    msgs = check_price(110, [Level(100, 3, "support")], [Level(120, 2, "resistance")])
    assert msgs[0].startswith("NO SIGNAL")


def test_breakout_and_breakdown():
    assert check_breakout(119, 122, [], [Level(120, 2, "resistance")])[0].startswith("BREAKOUT")
    assert check_breakout(101, 98, [Level(100, 3, "support")], [])[0].startswith("BREAKDOWN")
