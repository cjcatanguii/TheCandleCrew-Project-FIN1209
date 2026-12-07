# Preliminary Backtest Results

## Test setup

- Run date: 2026-12-08.
- Symbol: AAPL.
- Data: 15-minute OHLCV from Yahoo Finance using yfinance.
- Download settings: requested 60 days, regular-session bars only, auto-adjusted prices.
- Data source documentation: https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html
- Reported signal dates: 2026-09-21 to 2026-11-30. This is the span of the signals shown below, not necessarily the full downloaded data range.
- Market: Stock prices were used for an educational stock-share simulation inspired by futures-style risk rules. Actual futures contracts, margin, expiration, and contract costs were not modeled.
- Fundamentals: Not used. Signals use price data and indicators derived from those prices.

## Strategy rules tested

### Long

- MACD (12, 26, 9) on 15-minute closing prices.
- ATR (14) on 15-minute bars.
- Support and resistance use the low and high, respectively, of the preceding 26 completed bars, excluding the signal bar.
- Setup: the low reaches within 0.25 ATR of support, the close finishes above support, MACD is above its signal line, and the MACD histogram is rising.
- Entry: next 15-minute bar's open.
- Stop: one ATR below support.
- Target: resistance, only when planned reward is at least twice the risk.

### Short

- Uses the same MACD, ATR, support, and resistance calculations as the long setup.
- Setup: the high reaches within 0.25 ATR of resistance, the close finishes below resistance, MACD is below its signal line, and the MACD histogram is falling.
- Entry: next 15-minute bar's open.
- Stop: one ATR above resistance.
- Target: support, only when planned reward is at least twice the risk.

### Risk and exit rules

- Maximum planned risk: $100 per trade, with estimated costs included in position sizing.
- Each setup was evaluated over the next 26 available 15-minute bars.
- A win means the target was reached before the stop; a loss means the stop was reached first.
- If both stop and target were touched in one bar, the stop was counted first.
- A timeout exits at the close of the 26th bar. Timeout P&L can be positive or negative; timeouts are excluded from the resolved-trade win rate.
- Estimated trading cost: 5 basis points per side. This is a placeholder, not a verified brokerage or futures fee.

## Long results

| Measure | Result |
|---|---:|
| Trades | 3 |
| Wins | 1 |
| Losses | 2 |
| Timeouts | 0 |
| Win rate on resolved trades | 33.3% |
| Estimated costs | $53.92 |
| Net simulated P&L after estimated costs | +$17.04 |

| Signal time | Outcome | Entry | Exit | Shares | Estimated costs | Net P&L |
|---|---|---:|---:|---:|---:|---:|
| 2026-09-23 15:45 ET | Loss | $336.3200 | $335.0342 | 61 | $20.48 | -$98.91 |
| 2026-11-16 15:45 ET | Loss | $352.0000 | $350.3454 | 49 | $17.21 | -$98.28 |
| 2026-11-17 15:00 ET | Win | $350.3500 | $355.3600 | 46 | $16.23 | +$214.23 |

## Short results

| Measure | Result |
|---|---:|
| Trades | 5 |
| Wins | 1 |
| Losses | 2 |
| Timeouts | 2 |
| Win rate on resolved trades | 33.3% (1 win out of 3 resolved trades) |
| Estimated costs | $74.94 |
| Net simulated P&L after estimated costs | +$43.61 |

| Signal time | Outcome | Entry | Exit | Shares | Estimated costs | Net P&L |
|---|---|---:|---:|---:|---:|---:|
| 2026-09-21 14:45 ET | Loss | $338.6900 | $340.1429 | 55 | $18.67 | -$98.58 |
| 2026-11-04 13:15 ET | Timeout | $352.7900 | $346.3950 | 25 | $8.74 | +$151.14 |
| 2026-11-10 09:30 ET | Timeout | $351.0000 | $353.3900 | 34 | $11.97 | -$93.24 |
| 2026-11-11 13:45 ET | Loss | $354.9800 | $356.1542 | 65 | $23.11 | -$99.44 |
| 2026-11-30 09:30 ET | Win | $358.4550 | $352.8500 | 35 | $12.45 | +$183.73 |

## Sample size and limitations

Each side had fewer than 30 trades: 3 long and 5 short. The code requested 60 days of 15-minute data, and the support/resistance, MACD confirmation, and minimum 2:1 planned reward-to-risk conditions produced few signals. This is a small sample and does not establish that either strategy is profitable.