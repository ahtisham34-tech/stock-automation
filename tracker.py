"""
Automated Stock Data Tracker
Fetches historical stock data, cleans it, and logs it to a CSV file
that builds historical records over time.
"""

import yfinance as yf
import pandas as pd
import os
from datetime import datetime

# ---- CONFIG ----
TICKERS = ["AAPL", "MSFT", "TSLA", "GOOGL", "AMZN", "NVDA", "META", "NFLX"]
DATA_FILE = "data/stock_history.csv"


def fetch_stock_data(ticker):
    """Fetch a month of historical data for a given ticker."""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1mo")
    except Exception as e:
        print(f"[ERROR] Could not fetch {ticker}: {e}")
        return []

    if hist.empty:
        print(f"[WARNING] No usable data for {ticker}")
        return []

    hist = hist.reset_index()
    records = []
    for i in range(1, len(hist)):
        today = hist.iloc[i]
        yesterday = hist.iloc[i - 1]
        change_pct = ((today["Close"] - yesterday["Close"]) / yesterday["Close"]) * 100
        records.append({
            "date": today["Date"].strftime("%Y-%m-%d"),
            "ticker": ticker,
            "open": round(today["Open"], 2),
            "high": round(today["High"], 2),
            "low": round(today["Low"], 2),
            "close": round(today["Close"], 2),
            "volume": int(today["Volume"]),
            "change_pct": round(change_pct, 2),
        })
    return records


def clean_and_validate(record):
    """Basic data quality checks before saving."""
    if record is None:
        return None
    if record["close"] <= 0:
        print(f"[WARNING] Invalid close price for {record['ticker']}, skipping.")
        return None
    return record


def save_to_csv(records):
    """Append cleaned records to the historical CSV, avoiding duplicate same-day entries."""
    df_new = pd.DataFrame(records)

    if os.path.exists(DATA_FILE):
        df_existing = pd.read_csv(DATA_FILE)
        combined = pd.concat([df_existing, df_new], ignore_index=True)
        combined.drop_duplicates(subset=["date", "ticker"], keep="last", inplace=True)
    else:
        combined = df_new

    combined.to_csv(DATA_FILE, index=False)
    print(f"[INFO] Saved {len(records)} record(s) to {DATA_FILE}")


def print_summary(records):
    """Print a clean terminal summary showing only the latest entry per ticker."""
    latest_per_ticker = {}
    for r in records:
        latest_per_ticker[r["ticker"]] = r

    print("\n--- Daily Stock Summary ---")
    for r in latest_per_ticker.values():
        direction = "UP" if r["change_pct"] >= 0 else "DOWN"
        print(f"{r['ticker']}: ${r['close']} ({r['change_pct']}%) {direction}")
    print("----------------------------\n")


def run_tracker():
    print(f"[INFO] Running tracker at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    all_records = []

    for ticker in TICKERS:
        raw_list = fetch_stock_data(ticker)
        for raw in raw_list:
            cleaned = clean_and_validate(raw)
            if cleaned:
                all_records.append(cleaned)

    if all_records:
        save_to_csv(all_records)
        print_summary(all_records)
    else:
        print("[ERROR] No valid records fetched this run.")


if __name__ == "__main__":
    run_tracker()