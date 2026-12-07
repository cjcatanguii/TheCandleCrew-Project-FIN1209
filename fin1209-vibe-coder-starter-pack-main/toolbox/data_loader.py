"""Optional data loader scaffold.

Fetches US stock price data, caches it locally, and returns adjusted
OHLCV prices (splits and dividends applied). Swap the fetch function
for a different free source if you want, keep load() returning the
same shape: a DataFrame indexed by trading-day date with
Open/High/Low/Close/Volume columns.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

import pandas as pd

CACHE_DIR = Path(__file__).resolve().parent.parent / "data_cache"
CACHE_MAX_AGE_HOURS = 20
MAX_GAP_TRADING_DAYS = 5


def _cache_path(ticker: str, period: str) -> Path:
    return CACHE_DIR / f"{ticker.upper()}_{period}.csv"


def _cache_is_fresh(path: Path) -> bool:
    if not path.exists():
        return False
    age_hours = (time.time() - path.stat().st_mtime) / 3600
    return age_hours < CACHE_MAX_AGE_HOURS


def _fetch_from_yfinance(ticker: str, period: str = "6mo") -> pd.DataFrame:
    import yfinance as yf

    df = yf.download(ticker, period=period, interval="1d", auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index.name = "Date"
    return df[["Open", "High", "Low", "Close", "Volume"]]


def _clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows with no close, remove duplicate dates, and sort by date."""
    df = df[df["Close"].notna()]
    df = df[~df.index.duplicated(keep="last")]
    return df.sort_index()


def find_gaps(df: pd.DataFrame, max_gap_trading_days: int = MAX_GAP_TRADING_DAYS) -> list[str]:
    """Return a human-readable list of gaps larger than max_gap_trading_days
    between consecutive rows, measured in US business days."""
    gaps = []
    dates = df.index
    for i in range(1, len(dates)):
        trading_days_between = len(pd.bdate_range(dates[i - 1], dates[i])) - 1
        if trading_days_between > max_gap_trading_days:
            gaps.append(
                f"{dates[i - 1].date()} to {dates[i].date()} ({trading_days_between} trading days apart)"
            )
    return gaps


def load(ticker: str, period: str = "6mo", force_refresh: bool = False) -> pd.DataFrame:
    """Load adjusted daily OHLCV data for a ticker, using a local cache.

    Trading days only, splits and dividends already applied (adjusted
    prices). Rows with no close are dropped, duplicate dates are
    removed, and gaps larger than a few trading days are printed as a
    warning so you notice a stretch of missing data.

    The cache is keyed by both ticker and period, so asking for a
    different period does not silently return a stale file fetched
    for a different range.
    """
    CACHE_DIR.mkdir(exist_ok=True)
    path = _cache_path(ticker, period)

    if not force_refresh and _cache_is_fresh(path):
        return pd.read_csv(path, index_col="Date", parse_dates=True)

    df = _fetch_from_yfinance(ticker, period=period)
    if df.empty:
        raise ValueError(f"No data returned for ticker {ticker!r}. Check the symbol and your network.")

    df = _clean(df)

    gaps = find_gaps(df)
    for gap in gaps:
        print(f"WARNING: {ticker} has a gap in trading data: {gap}")

    df.to_csv(path)
    return df


if __name__ == "__main__":
    tickers = sys.argv[1:] or ["AAPL"]
    for t in tickers:
        was_cached = _cache_is_fresh(_cache_path(t, "6mo"))
        data = load(t)
        print(f"{t}: {len(data)} rows, {data.index.min().date()} to {data.index.max().date()}, "
              f"{'served from cache' if was_cached else 'fetched fresh'}")
        print(data.tail(3))
