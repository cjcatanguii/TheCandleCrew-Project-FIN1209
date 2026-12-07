# Strategy card

Document every rule your program uses to make a prediction. See `docs/strategy.md` for the full guidance.

## Rule 1

- Name:
- Rationale:
- Source: (a textbook chapter, a paper, a known indicator name, or "our own idea" with reasoning below)
- Parameters:
- Example trigger:

## Rule 2

- Name:
- Rationale:
- Source:
- Parameters:
- Example trigger:

<!-- Add more rules as needed, same shape. -->

## Combining rules (if more than one)

- How do the rules combine into a single call? (a vote, a weighted score, a priority order)

## Fundamentals caution

- Does this strategy use fundamentals data (earnings, revenue, ratios)? If yes, how did you avoid using today's restated figures to predict a past date?

## Initial strategy idea

- Focus: AAPL momentum.
- Output: Buy/sell signals for a simulated futures-style position, based on AAPL stock prices.
- Data: Yahoo Finance through yfinance.
- Win condition: The simulation gains capital while applying stop-loss and take-profit rules.
- Momentum indicator and exact entry/exit rules: To be decided.
- Stop-loss and take-profit levels: To be decided.
- Test scope: This is a simulation based on AAPL stock data, not actual futures-contract performance.
- Momentum indicator: Daily MACD (12, 26, 9); RSI is not used.
- Long confirmation: MACD line is above its signal line, and the MACD histogram is higher than the previous session.
- Evaluation: Treat these settings as a starting hypothesis. Compare results on a chronological holdout period to measure whether MACD confirmation improves accuracy.
- Support/resistance: Consider these as optional confirmation if levels can be defined consistently from past price data.
- Support and resistance must be calculated from earlier price bars only. Generate the signal after the close and simulate entry at the next session's open
- Indicator settings, signal thresholds, support/resistance rules, and stop/take-profit levels: To be decided and documented before the final test.
- Planned risk-to-reward ratio: 1:2, meaning the take-profit distance is twice the stop-loss distance for each simulated trade. Exact stop and target levels are still to be defined.
