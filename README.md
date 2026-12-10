# TrendLens by the Candle Crew



**FIN1209 final project**



TrendLens is an educational project that evaluates a 15-minute AAPL momentum strategy using a stock-price-based, futures-style simulation. It looks for support bounces confirmed by MACD (12, 26, 9) and a 50-bar EMA trend filter: longs require the close above the EMA, and shorts require the close below it. It uses support and resistance from the prior 26 bars, a stop one ATR beyond support or resistance, and a target at the opposite level only when the planned reward is at least twice the risk. The strategy uses yfinance data and is evaluated with a pre-specified backtest; results do not represent actual futures performance or financial advice.


> Educational project, not financial advice.
> 
