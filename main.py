"""Command-line entry point.

Example:
    python main.py RELIANCE.NS
    python main.py AAPL TSLA --period 1y --window 7 --chart
"""

import argparse
import os

from sr_bot.chart import save_chart
from sr_bot.data import load_prices
from sr_bot.levels import find_levels
from sr_bot.signals import check_breakout, check_price


def analyse(symbol, args):
    df = load_prices(symbol, args.period)
    supports, resistances = find_levels(df, args.window, args.tolerance, args.top)
    close = float(df["Close"].iloc[-1])
    prev_close = float(df["Close"].iloc[-2])

    print(f"\n=== {symbol} | last close {close:.2f} ===")
    print("Resistance:", ", ".join(f"{lv.price} ({lv.touches}x)" for lv in resistances) or "none found (price is at a recent high)")
    print("Support:   ", ", ".join(f"{lv.price} ({lv.touches}x)" for lv in supports) or "none found (price is at a recent low)")
    for msg in check_breakout(prev_close, close, supports, resistances) + check_price(close, supports, resistances, args.near):
        print(" ->", msg)

    if args.chart:
        os.makedirs("charts", exist_ok=True)
        path = save_chart(df, supports, resistances, symbol, f"charts/{symbol}.png")
        print(" chart saved:", path)


def main():
    parser = argparse.ArgumentParser(description="Find support and resistance levels for stocks.")
    parser.add_argument("symbols", nargs="+", help="tickers, e.g. AAPL or RELIANCE.NS")
    parser.add_argument("--period", default="6mo", help="history to use: 3mo, 6mo, 1y (default 6mo)")
    parser.add_argument("--window", type=int, default=5, help="days on each side for a swing point (default 5)")
    parser.add_argument("--tolerance", type=float, default=1.0, help="%% gap to merge close levels (default 1.0)")
    parser.add_argument("--near", type=float, default=1.5, help="%% distance that counts as 'near' (default 1.5)")
    parser.add_argument("--top", type=int, default=3, help="levels to show on each side (default 3)")
    parser.add_argument("--chart", action="store_true", help="save a PNG chart in charts/")
    args = parser.parse_args()

    for symbol in args.symbols:
        try:
            analyse(symbol, args)
        except ValueError as err:
            print(f"\n{symbol}: {err}")


if __name__ == "__main__":
    main()
