from __future__ import annotations

from toolbox import data_loader
from toolbox.tests.conftest import make_synthetic_prices


def test_load_uses_cache_on_second_call(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "CACHE_DIR", tmp_path)

    calls = {"fetches": 0}

    def fake_fetch(ticker, period="6mo"):
        calls["fetches"] += 1
        return make_synthetic_prices(rows=60)

    monkeypatch.setattr(data_loader, "_fetch_from_yfinance", fake_fetch)

    first = data_loader.load("TEST")
    second = data_loader.load("TEST")

    assert calls["fetches"] == 1, "second load() should be served from cache, not fetched again"
    assert len(first) == len(second)
    assert (tmp_path / "TEST_6mo.csv").exists()


def test_load_keys_cache_by_period(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "CACHE_DIR", tmp_path)

    def fake_fetch(ticker, period="6mo"):
        rows = 60 if period == "6mo" else 250
        return make_synthetic_prices(rows=rows)

    monkeypatch.setattr(data_loader, "_fetch_from_yfinance", fake_fetch)

    six_month = data_loader.load("TEST", period="6mo")
    one_year = data_loader.load("TEST", period="1y")

    assert len(six_month) != len(one_year)
    assert (tmp_path / "TEST_6mo.csv").exists()
    assert (tmp_path / "TEST_1y.csv").exists()


def test_find_gaps_detects_a_large_gap():
    import pandas as pd

    dates = pd.bdate_range("2026-01-01", periods=10).tolist()
    # Remove a stretch of days to create a gap bigger than the default threshold.
    dates = dates[:3] + dates[8:]
    df = make_synthetic_prices(rows=len(dates))
    df.index = pd.DatetimeIndex(dates)

    gaps = data_loader.find_gaps(df, max_gap_trading_days=2)
    assert len(gaps) == 1


def test_load_raises_on_empty_result(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "CACHE_DIR", tmp_path)

    def fake_fetch(ticker, period="6mo"):
        return make_synthetic_prices(rows=0)

    monkeypatch.setattr(data_loader, "_fetch_from_yfinance", fake_fetch)

    try:
        data_loader.load("EMPTY")
        assert False, "expected a ValueError for an empty result"
    except ValueError:
        pass
