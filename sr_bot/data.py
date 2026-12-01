"""Download daily price data."""

import pandas as pd
import yfinance as yf


def load_prices(symbol: str, period: str = "6mo") -> pd.DataFrame:
    """Return a DataFrame with Open, High, Low, Close columns for one symbol.

    symbol: ticker as Yahoo Finance knows it, e.g. "AAPL" or "RELIANCE.NS"
    period: how far back to go, e.g. "3mo", "6mo", "1y"
    """
    df = yf.download(symbol, period=period, interval="1d", progress=False, auto_adjust=True)
    if df.empty:
        raise ValueError(f"No data found for '{symbol}'. Check the ticker name.")

    # Newer yfinance versions return two-level column names, keep only the first.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    return df[["Open", "High", "Low", "Close"]].dropna()
