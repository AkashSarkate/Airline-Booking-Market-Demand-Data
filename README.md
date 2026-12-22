# Airline Booking Market Demand Dashboard

[![Flask CI](https://github.com/AkashSarkate/Airline-Booking-Market-Demand-Data/actions/workflows/ci.yml/badge.svg)](https://github.com/AkashSarkate/Airline-Booking-Market-Demand-Data/actions/workflows/ci.yml)

A Python Flask web application that visualizes and explores sample airline route demand and price trends using interactive Plotly charts. Built as part of a technical assessment for an internship opportunity.

---

## Features

- Filter flights by origin and destination airport codes (case-insensitive, with a reset link).
- Interactive Plotly Express **bar chart** of popular routes and **line chart** of average price over time.
- Summary lists for popular routes, average prices per route, and top high-demand dates.
- Bookmark routes into SQLite (`Bookmark` table) using the actual `Flight.id` and view saved bookmarks on `/admin`.
- Empty-state handling when no flights match a filter or the database has no records.

## Data Source

> **Sample / mock data:** This project currently uses **6 hardcoded sample flights** defined in `get_mock_data()` (`data_utils.py`). It does **not** connect to a live airline API or external dataset.

### Findings From the Sample Dataset

| Route | Bookings | Average Price |
|---|---:|---:|
| `SYD-MEL` | 3 | \$150.00 |
| `SYD-BNE` | 1 | \$200.00 |
| `MEL-SYD` | 1 | \$140.00 |
| `BNE-MEL` | 1 | \$170.00 |

- Most frequent sample route: **`SYD-MEL`** (3 of 6 records).
- Highest sample fare: **`SYD-BNE`** (\$200.00 on `2025-07-05`); lowest: **`MEL-SYD`** (\$140.00 on `2025-07-06`).
- Peak sample dates: **`2025-07-04`** (2 bookings, avg \$152.50) and **`2025-07-06`** (2 bookings, avg \$142.50).

## Tech Stack

- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Data & Charts:** Pandas, Plotly Express
- **Database:** SQLite (local `database.db`, gitignored)
- **Frontend:** Jinja2 templates, Bootstrap 5 (CDN)
- **CI:** GitHub Actions (`.github/workflows/ci.yml`)

## Setup Steps

```bash
# 1. Clone the repository
git clone https://github.com/AkashSarkate/Airline-Booking-Market-Demand-Data.git
cd Airline-Booking-Market-Demand-Data

# 2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python3 app.py
```

Open:
- `http://127.0.0.1:5000/` — main dashboard
- `http://127.0.0.1:5000/admin` — bookmarked routes

Run tests:
```bash
python3 -m unittest -v test_app.py
```

## Screenshots

*To be added after running locally — capture screenshots of the main dashboard charts and `/admin` bookmarks page.*

## Design Decisions & Limitations

- **Mock data for reproducibility:** `init_db()` seeds sample rows automatically on startup when running `python3 app.py` so the dashboard works offline without API keys.
- **SQLAlchemy + Pandas:** Keeps database persistence and aggregation simple for small datasets; for larger datasets, grouping/filtering should move to SQL queries.
- **Environment-controlled debug mode:** `FLASK_DEBUG` defaults to `0` (production-safe default).
- **Bookmarking behavior:** Clicking Bookmark on a route saves the first matching `Flight.id` for that route (not duplicate-deduplicated).
- **No authentication on `/admin`:** Anyone who can reach the server can view saved bookmarks.
