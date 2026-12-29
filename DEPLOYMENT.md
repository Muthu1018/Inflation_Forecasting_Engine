# Inflation Forecasting Engine — Complete Project

## Included
- `data/inflation_data.csv` — 132 monthly records, 2015–2025
- `Inflation_Dashboard_3Pages_Improved.pbix` — improved 3-page Power BI dashboard
- `forecast/forecast.py` — damped-trend exponential smoothing forecast
- `backend/app.py` — Flask API
- `frontend/index.html` — premium dark web dashboard

## Run locally
```bash
pip install -r requirements.txt
python forecast/forecast.py
python -m backend.app
```
Open http://127.0.0.1:5000

## API endpoints
- `GET /api/health`
- `GET /api/summary`
- `GET /api/data`
- `GET /api/data?year=2025`
- `GET /api/forecast?months=6`
- `GET /api/insights`

## Deploy on Render
1. Upload this folder to GitHub.
2. In Render, choose New → Blueprint and select the repository, or New → Web Service.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn backend.app:app`
5. Deploy. Render will provide the live URL.

## Data-quality rule
October 2025 CPI was not collected by BLS during the U.S. government shutdown. It remains blank, is excluded from calculations and is never estimated.
