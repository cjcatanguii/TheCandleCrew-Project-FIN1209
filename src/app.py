"""Optional Streamlit app template.

Run with: streamlit run toolbox/app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Streamlit runs this file directly as a script, so the repo root is not
# automatically on sys.path. Add it so `from toolbox import ...` resolves
# whether this is run as `streamlit run toolbox/app.py` from the repo root
# or from somewhere else.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st

from toolbox import backtest, data_loader

st.set_page_config(page_title="FIN1209 project", layout="centered")

st.title("Your project name here")

st.warning("Educational project, not financial advice.")

st.write(
    "Replace this app with your own. This template shows the shape: pick a "
    "ticker, show a prediction, show the backtest scorecard."
)

ticker = st.text_input("Ticker", value="AAPL").upper().strip()

if st.button("Load data and run"):
    with st.spinner(f"Loading {ticker} and running the backtest..."):
        try:
            history = data_loader.load(ticker)
            date_range = f"{history.index.min().date()} to {history.index.max().date()}"
            st.write(f"Loaded {len(history)} rows, {date_range}.")
            st.line_chart(history["Close"])

            scorecard = backtest.run([ticker])
            st.subheader("Scorecard")
            st.write(f"Date range: {scorecard.start_date} to {scorecard.end_date}")
            st.write(f"Sample size: {scorecard.sample_size}")
            st.write(f"Win rate: {scorecard.win_rate:.1%}")
            st.write(f"Strategy return: {scorecard.strategy_return_pct:+.2f}%")
            st.write(f"Buy-and-hold baseline: {scorecard.baseline_return_pct:+.2f}%")
        except Exception as exc:  # noqa: BLE001
            st.error(f"Something went wrong: {exc}")

st.caption("Educational project, not financial advice.")
