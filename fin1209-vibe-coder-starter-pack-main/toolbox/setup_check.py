"""Checks that your environment is ready. Run this first.

python toolbox/setup_check.py

Pass --offline to skip the live network check. Automated CI uses
--offline, since a live pull to a free data source can fail at
random on a shared runner and that is not a real setup problem.
"""

from __future__ import annotations

import importlib
import sys

REQUIRED_PACKAGES = ["pandas", "yfinance", "streamlit", "pytest", "ruff"]
MIN_PYTHON = (3, 9)


def check_python_version() -> bool:
    ok = sys.version_info >= MIN_PYTHON
    label = "ok" if ok else "FAIL"
    print(f"[{label}] Python version: {sys.version.split()[0]} (need >= {'.'.join(map(str, MIN_PYTHON))})")
    return ok


def check_packages() -> bool:
    all_ok = True
    for package in REQUIRED_PACKAGES:
        try:
            importlib.import_module(package)
            print(f"[ok] {package} is installed")
        except ImportError:
            print(f"[FAIL] {package} is not installed. Run: pip install -r toolbox/requirements.txt")
            all_ok = False
    return all_ok


def check_network() -> bool:
    try:
        import yfinance as yf

        df = yf.download("AAPL", period="5d", progress=False)
        ok = not df.empty
        label = "ok" if ok else "FAIL"
        print(f"[{label}] network and data source reachable (pulled {len(df)} rows for AAPL)")
        return ok
    except Exception as exc:  # noqa: BLE001
        print(f"[FAIL] could not reach the data source: {exc}")
        return False


def main() -> int:
    offline = "--offline" in sys.argv
    results = [check_python_version(), check_packages()]
    if offline:
        print("[skip] network check (--offline)")
    else:
        results.append(check_network())
    if all(results):
        print("\nAll checks passed. You are ready to go.")
        return 0
    print("\nSome checks failed. Fix the items marked FAIL above before continuing.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
