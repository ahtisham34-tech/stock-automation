# Automated Stock Data Tracker

A Python automation project that fetches daily stock market data, cleans it, and maintains a growing historical CSV — fully automated using Windows Task Scheduler, requiring zero manual intervention.

## What It Does

- Fetches daily OHLCV (Open, High, Low, Close, Volume) data for 8 major tech stocks using the `yfinance` API
- Validates and cleans the data (rejects invalid/zero prices)
- Appends new records to a historical CSV without creating duplicates
- Calculates day-over-day percentage change for each stock
- Runs automatically every day at a scheduled time via Windows Task Scheduler

## Tech Stack

- **Python** — core scripting
- **pandas** — data cleaning and CSV management
- **yfinance** — stock market data API
- **Windows Task Scheduler** — automation/scheduling layer

## Project Structure

```stock-automation/

├── venv/                  # virtual environment (excluded via .gitignore)

├── data/

│   └── stock_history.csv  # growing historical dataset

├── tracker.py              # main script

├── run_tracker.bat         # batch file used by Task Scheduler

└── README.md
```
## Setup Instructions

**1. Clone the repo and navigate into it**

```bash
git clone https://github.com/ahtisham34-tech/stock-data-automation.git
cd stock-data-automation
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/Scripts/activate
```

**3. Install dependencies**

```bash
pip install yfinance pandas
```

**4. Run the script manually to test**

```bash
python tracker.py
```

**5. Automate it with Windows Task Scheduler**

Create a `run_tracker.bat` file in the project root:

```bat
@echo off
cd /d D:\Projects\stock-automation
call venv\Scripts\activate
python tracker.py
```

Then in Task Scheduler:
- Create Basic Task → Daily trigger → set your preferred time
- Action: Start a Program → select `run_tracker.bat`
- Finish

## Challenges & Solutions

**Challenge:** yfinance does not support Pakistan Stock Exchange (PSX) tickers, only major global exchanges.
**Solution:** Used US-listed tech stocks (AAPL, MSFT, TSLA, etc.) instead, keeping the architecture identical — the same script works with any yfinance-supported ticker.

**Challenge:** Running the script multiple times in a day created duplicate rows for the same date.
**Solution:** Implemented `drop_duplicates()` on `(date, ticker)` so re-running the script is always safe.

**Challenge:** True hands-off automation requires the machine to be on at the scheduled time — a local Task Scheduler can't trigger if the laptop is off or asleep.
**Solution:** Scheduled the task for a time when the machine is typically already in use. The next iteration of this project will move scheduling to a cloud-based scheduler (GitHub Actions) for true 24/7 automation independent of any local machine.

## Future Improvements

- Move scheduling to GitHub Actions for cloud-based, always-on automation
- Add email/Slack alerts for significant daily price movements
- Build a Power BI dashboard on top of the growing CSV history

## Author

**Ahtisham Syed**
[LinkedIn](https://www.linkedin.com/in/ahtisham-syed-767a08254) · [GitHub](https://github.com/ahtisham34-tech) · [Portfolio](https://ahtishamsyed.me)
