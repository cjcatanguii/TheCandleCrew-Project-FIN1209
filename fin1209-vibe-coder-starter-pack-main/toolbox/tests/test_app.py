from __future__ import annotations

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parent.parent / "app.py"


def test_app_renders_without_exception_and_shows_disclaimer():
    at = AppTest.from_file(str(APP_PATH))
    at.run()

    assert not at.exception

    page_text = " ".join(w.value for w in at.warning) + " ".join(c.value for c in at.caption)
    assert "not financial advice" in page_text
