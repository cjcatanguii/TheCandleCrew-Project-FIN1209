from __future__ import annotations

from toolbox import backtest, strategy_example


def test_walk_forward_counts_correctly(synthetic_prices):
    wins, total, strategy_return, baseline_return, tested_dates = backtest._walk_forward(
        synthetic_prices, test_days=21, predict_fn=strategy_example.predict
    )
    assert total == 21
    assert len(tested_dates) == 21
    assert 0 <= wins <= total
    assert isinstance(strategy_return, float)
    assert isinstance(baseline_return, float)


def test_always_up_strategy_matches_the_baseline_exactly(synthetic_prices):
    def always_up(history):
        return "up"

    _, _, strategy_return, baseline_return, _ = backtest._walk_forward(
        synthetic_prices, test_days=21, predict_fn=always_up
    )
    # Always calling "up" holds a long position every tested day, so its
    # compounded return must equal the buy-and-hold baseline over the same span.
    assert abs(strategy_return - baseline_return) < 1e-9


def test_run_produces_a_complete_scorecard(monkeypatch, synthetic_prices):
    monkeypatch.setattr(backtest.data_loader, "load", lambda ticker, period="1y": synthetic_prices)

    scorecard = backtest.run(["TEST"], test_days=21)

    assert scorecard.sample_size == 21
    assert 0.0 <= scorecard.win_rate <= 1.0
    assert scorecard.tickers == ["TEST"]
    assert scorecard.start_date <= scorecard.end_date
