# TrendLens



**Candle Crew · FIN1209 final project**



TrendLens is an educational forecasting project that tests a simple next-session AAPL signal using recent relative strength versus SPY and a 20-session trend filter. The approach is a hypothesis and must be evaluated with a pre-specified, leakage-free backtest before any performance claim is made.



> Educational project, not financial advice.
> 

## Initial AAPL 15-minute strategy

- Data: AAPL 15-minute stock prices from yfinance. This is a stock-price simulation, not actual futures-contract performance.
- MACD: Use (12, 26, 9) on 15-minute closes. At a bar close, confirm a long signal when the MACD line is above its signal line and the histogram is rising from the previous bar.
- Support: Lowest low of the 26 completed 15-minute bars before the signal bar.
- Resistance: Highest high of those same 26 prior bars.
- Long setup: Price enters the support zone and closes back above support.
- Entry: Next 15-minute bar’s open.
- Stop: One ATR below support.
- Target: Resistance, only if the planned reward is at least twice the risk.
- RSI: Not used.
- ATR period, maximum holding time, and accuracy definition: ATR(14), using 14 fifteen-minute bars.
