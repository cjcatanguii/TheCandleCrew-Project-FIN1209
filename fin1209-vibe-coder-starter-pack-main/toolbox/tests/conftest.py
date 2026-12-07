from __future__ import annotations

import numpy as np
import pandas as pd
import pytest


def make_synthetic_prices(rows: int = 200, seed: int = 7) -> pd.DataFrame:
    """A small synthetic OHLCV series, trading-day spaced, for tests that
    should not depend on network access."""
    rng = np.random.default_rng(seed)
    dates = pd.bdate_range(end=pd.Timestamp.today().normalize(), periods=rows)
    daily_returns = rng.normal(loc=0.0003, scale=0.012, size=rows)
    close = 100 * (1 + daily_returns).cumprod()

    df = pd.DataFrame(
        {
            "Open": close * (1 - 0.001),
            "High": close * (1 + 0.004),
            "Low": close * (1 - 0.004),
            "Close": close,
            "Volume": rng.integers(1_000_000, 5_000_000, size=rows),
        },
        index=dates,
    )
    df.index.name = "Date"
    return df


@pytest.fixture
def synthetic_prices() -> pd.DataFrame:
    return make_synthetic_prices()
