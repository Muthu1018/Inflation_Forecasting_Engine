import os
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
from .forecast_model import forecast, load_rows, summary

ROOT = Path(__file__).resolve().parents[1]
FRONTEND = ROOT / 'frontend'
app = Flask(__name__)

@app.after_request
def cors(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

@app.get('/')
def home():
    return send_from_directory(FRONTEND, 'index.html')

@app.get('/api/health')
def health():
    return jsonify({'status':'ok','service':'Inflation Forecasting Engine API'})

@app.get('/api/summary')
def api_summary():
    return jsonify(summary())

@app.get('/api/data')
def api_data():
    year = request.args.get('year', type=int)
    rows = load_rows()
    if year:
        rows = [r for r in rows if r['year'] == year]
    return jsonify({'count':len(rows),'data':rows})

@app.get('/api/forecast')
def api_forecast():
    months = min(max(request.args.get('months', 6, type=int), 1), 24)
    return jsonify(forecast(months))

@app.get('/api/insights')
def api_insights():
    return jsonify({'insights':[
        'Inflation peaked at 8.98% in June 2022.',
        'Latest inflation is 2.65% in December 2025.',
        'WTI oil price and inflation correlation is 0.83; correlation does not prove cause.',
        'Inflation cooled after the Federal Funds Rate increased.',
        'October 2025 CPI is missing because BLS did not collect it during the government shutdown.'
    ]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
