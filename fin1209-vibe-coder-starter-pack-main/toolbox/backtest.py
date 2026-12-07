"""Optional backtest scaffold.

Walk-forward split, a naive buy-and-hold baseline, and the shared
scorecard fields printed at the end: win rate, sample size, date
range, and the baseline comparison.

No look-ahead: at each simulated prediction, the strategy only sees
data up to and including the previous trading day. The baseline is
computed over the exact same span of days as the strategy, so the
two numbers are directly comparable.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass

import pandas as pd

from toolbox import data_loader, strategy_example

MIN_HISTORY = 50  # matches strategy_example.LONG_WINDOW


@dataclass
class ScoreCard:
    tickers: list[str]
    start_date: str
    end_date: str
    sample_size: int
    wins: int
    strategy_return_pct: float
    baseline_return_pct: float

    @property
    def win_rate(self) -> float:
        return self.wins / self.sample_size if self.sample_size else 0.0

    def print_report(self) -> None:
        print("=== Scorecard ===")
        print(f"Tickers tested: {', '.join(self.tickers)}")
        print(f"Date range (tested days): {self.start_date} to {self.end_date}")
        print(f"Sample size (number of calls): {self.sample_size}")
        if self.sample_size < 30:
            print("NOTE: sample size is below 30. Report and explain this if you submit it.")
        print(f"Win rate: {self.win_rate:.1%}")
        print(f"Strategy return over period: {self.strategy_return_pct:+.2f}%")
        print(f"Buy-and-hold baseline return over same period: {self.baseline_return_pct:+.2f}%")


def _walk_forward(history: pd.DataFrame, test_days: int, predict_fn):
    """Walk forward over the last test_days predictions.

    Returns (wins, total, strategy_return_pct, baseline_return_pct, tested_dates).

    The baseline is the buy-and-hold return from the close right
    before the first tested day to the close on the last tested day,
    the same span the strategy's calls cover, so the two numbers are
    directly comparable.
    """
    closes = history["Close"]
    total_rows = len(history)
    test_start_idx = max(MIN_HISTORY, total_rows - test_days - 1)

    wins = 0
    total = 0
    equity = 1.0
    tested_dates = []
    for i in range(test_start_idx, total_rows - 1):
        seen_so_far = history.iloc[: i + 1]  # up to and including day i, nothing from the future
        prediction = predict_fn(seen_so_far)

        day_return = closes.iloc[i + 1] / closes.iloc[i] - 1
        actual_move = "up" if day_return > 0 else "down"
        if prediction == actual_move:
            wins += 1
        if prediction == "up":
            equity *= 1 + day_return
        total += 1
        tested_dates.append(history.index[i + 1])

    strategy_return_pct = (equity - 1) * 100
    baseline_return_pct = (closes.iloc[-1] / closes.iloc[test_start_idx] - 1) * 100
    return wins, total, strategy_return_pct, baseline_return_pct, tested_dates


def run(tickers: list[str], test_days: int = 21, predict_fn=strategy_example.predict) -> ScoreCard:
    total_wins = 0
    total_calls = 0
    strategy_returns = []
    baseline_returns = []
    all_dates = []

    for ticker in tickers:
        history = data_loader.load(ticker, period="1y")
        wins, calls, strategy_return, baseline_return, tested_dates = _walk_forward(
            history, test_days, predict_fn
        )
        total_wins += wins
        total_calls += calls
        strategy_returns.append(strategy_return)
        baseline_returns.append(baseline_return)
        all_dates.extend(tested_dates)

    return ScoreCard(
        tickers=tickers,
        start_date=str(min(all_dates).date()),
        end_date=str(max(all_dates).date()),
        sample_size=total_calls,
        wins=total_wins,
        strategy_return_pct=sum(strategy_returns) / len(strategy_returns),
        baseline_return_pct=sum(baseline_returns) / len(baseline_returns),
    )


if __name__ == "__main__":
    tickers = sys.argv[1:] or ["AAPL", "MSFT"]
    scorecard = run(tickers)
    scorecard.print_report()
