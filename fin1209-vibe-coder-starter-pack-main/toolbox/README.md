# Toolbox (optional)

Everything in this folder is optional. Use it, replace parts of it, or ignore it and build your own. Nothing here is required for grading, the rubrics grade your actual program and your actual honest test, not whether you used these files.

## What is here

- `data_loader.py`: pulls US stock price data (yfinance by default, swappable), caches it locally, uses adjusted prices, and handles missing days, splits, and dividends.
- `backtest.py`: runs a walk-forward backtest against a prediction function, computes a buy-and-hold baseline, and prints the shared scorecard fields.
- `strategy_example.py`: one working example rule, a 20-day versus 50-day moving average crossover. **Replace this.** Submitting it unchanged earns no strategy points, and the submission check detects it.
- `app.py`: a Streamlit app template with the "educational project, not financial advice" disclaimer already in place.
- `setup_check.py`: checks that your environment has what it needs (Python version, required packages, network access for the data source).
- `requirements.txt`: the Python packages these scripts use.
- `tests/`: a small test suite for `data_loader.py` and `backtest.py`.
- `pyproject.toml` at the repo root (if copied in) configures `ruff` for linting.

## Setup

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r toolbox/requirements.txt
python toolbox/setup_check.py
```

## Running the pieces

```
python -m toolbox.data_loader AAPL          # fetch and cache one ticker
python -m toolbox.backtest AAPL MSFT         # run the walk-forward backtest and print the scorecard
streamlit run toolbox/app.py                 # launch the app template
pytest toolbox/tests                         # run the tests
ruff check toolbox                           # lint
```

## If you replace a piece

Keep the same shape so the rest of the toolbox still works:
- `data_loader.load(ticker)` should keep returning a pandas DataFrame with adjusted OHLCV columns.
- A prediction function passed to `backtest.run()` should keep the same signature: it takes the data available up to a date, and returns a call.
- The scorecard fields `backtest.py` prints should stay the same, so your results are comparable to other teams' and to `RESULTS.md` at the root of your repository.

You do not have to use any of this. If you write your own data loading, backtest, or app, just make sure it follows the rules in `docs/data.md`, `docs/backtesting.md`, and `docs/fair-play-rules.md`.
