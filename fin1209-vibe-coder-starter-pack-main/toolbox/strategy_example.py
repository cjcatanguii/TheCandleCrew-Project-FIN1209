"""REPLACE THIS. Sample strategy only.

This is a single working example rule so the backtest can run on day
one. It is a 20-day versus 50-day moving average crossover, one of
the simplest technical rules there is.

Submitting this file unchanged earns no strategy points. The
submission-check skill looks for the marker below and flags it.

SAMPLE_STRATEGY_UNCHANGED_MARKER = True
"""

from __future__ import annotations

import pandas as pd

SHORT_WINDOW = 20
LONG_WINDOW = 50


def predict(history: pd.DataFrame) -> str:
    """Predict "up" or "down" for the next trading day.

    history: a DataFrame of past OHLCV data up to and including the
    most recent available trading day, with a "Close" column. Only
    data already in `history` is used, nothing from the future.

    Returns "up" if the short moving average is above the long moving
    average (a simple momentum signal), "down" otherwise.
    """
    if len(history) < LONG_WINDOW:
        raise ValueError(f"Need at least {LONG_WINDOW} rows of history, got {len(history)}.")

    closes = history["Close"]
    short_ma = closes.rolling(SHORT_WINDOW).mean().iloc[-1]
    long_ma = closes.rolling(LONG_WINDOW).mean().iloc[-1]

    return "up" if short_ma > long_ma else "down"
