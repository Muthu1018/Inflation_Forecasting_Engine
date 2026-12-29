# Inflation Forecasting Engine

An end-to-end data analytics project that analyses U.S. inflation and related economic indicators from **2015 to 2025**, visualises the results through Power BI and a live web dashboard, and forecasts inflation for the first half of **2026**.

## Live Dashboard

**Website:** https://muthu1018.github.io/Inflation_Forecasting_Engine/

The live dashboard includes period filters, indicator comparison, KPI cards, trend analysis, yearly summaries, category distribution, oil-price correlation, key insights and a six-month forecast.

## Project Objective

The objective is to understand how inflation changes over time, identify its relationship with interest rates, unemployment and crude-oil prices, and build an early-warning dashboard that supports better economic and business decisions.

## Key Findings

- Inflation peaked at **8.98% in June 2022**.
- Latest inflation was **2.65% in December 2025**, with CPI at **326.031**.
- Average inflation across the available 2015–2025 observations was approximately **2.86%**.
- WTI crude-oil price showed a strong positive correlation with inflation (**r = 0.83**).
- There were **26 high-inflation months** above 4%.
- The January–June 2026 forecast remains close to **2.6%**, indicating a stable but still above-target inflation environment.

## Dataset

The project uses **132 monthly records** covering January 2015 to December 2025.

Main indicators include:

- Consumer Price Index (CPI)
- CPI month-on-month change
- CPI year-on-year inflation
- Federal Funds Rate
- Real interest rate
- Unemployment rate
- WTI crude-oil price
- Inflation category

### October 2025 Data Quality Note

October 2025 CPI was not collected or published because of the U.S. federal government shutdown. The value is therefore kept **blank and flagged**, excluded from calculations, and never replaced with a previous-month value or an average. Consequently, 2025 averages are calculated using **11 available CPI months**.

## Tools and Technologies

- **Python** — data cleaning, analysis and forecasting
- **MySQL** — database storage and SQL analysis
- **Power BI** — executive and analytical dashboards
- **Flask** — backend API
- **HTML, CSS and JavaScript** — interactive web dashboard
- **GitHub Pages** — live frontend hosting
- **Render configuration** — prepared for Flask backend deployment

## Project Workflow

1. Collected monthly economic indicator data.
2. Cleaned and validated the dataset using Python.
3. Flagged the missing October 2025 CPI observation.
4. Stored and analysed the data using MySQL.
5. Built KPI cards, slicers and visual analysis in Power BI.
6. Developed a damped-trend exponential-smoothing forecast model.
7. Created Flask API endpoints for summary, data, forecast and insights.
8. Recreated the advanced dashboard as a responsive web application.
9. Hosted the frontend through GitHub Pages.

## Forecast Model

The forecast uses **damped-trend exponential smoothing** trained on the latest 36 available inflation observations. Recent months receive greater weight, while damping prevents the trend from increasing or decreasing unrealistically.

The model produces a six-month indicative forecast with an uncertainty band. It is a statistical projection and does not account for future policy changes, energy shocks, wars or supply disruptions.

## Flask API

The backend provides the following endpoints:

```text
GET /api/health
GET /api/summary
GET /api/data?year=2025
GET /api/forecast?months=6
GET /api/insights
```

GitHub Pages hosts the frontend dashboard. The Flask backend code is included in this repository and can be deployed separately on a Python hosting service such as Render.

## Repository Structure

```text
Inflation_Forecasting_Engine/
├── backend/                 # Flask API and forecast model
├── cleaned_data/            # Cleaned project data
├── data/                    # Dashboard dataset
├── forecast/                # Forecast script and outputs
├── frontend/                # Web dashboard source
├── raw_data/                # Original source data
├── index.html               # GitHub Pages live dashboard
├── dataset_code.py          # Data preparation code
├── sql_analysis.sql         # MySQL analysis queries
├── requirements.txt         # Python dependencies
├── render.yaml              # Render deployment configuration
└── README.md
```

## Run Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python -m backend.app
```

Then open the local address displayed in the terminal.

## Power BI Dashboard

The Power BI dashboard and live website are two presentation layers of the same project. The `.pbix` file is designed for Power BI Desktop, while the website recreates the same KPIs, charts, filters and insights for browser-based access and live hosting.

## Conclusion

This project demonstrates a complete data-analytics workflow—from raw economic data to cleaning, SQL analysis, Power BI visualisation, Python forecasting, API development and live web deployment. The dashboard acts as an early-warning tool: inflation near 2% requires normal monitoring, 2–4% requires close observation of oil, food and policy rates, and inflation above 4% requires immediate action.
