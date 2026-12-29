import csv, json, math
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'inflation_data.csv'

def load_rows():
    with DATA.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ('year','month'):
            r[k] = int(r[k])
        for k in ('cpi','cpi_mom_pct','cpi_yoy_pct','fed_funds_rate','real_interest_rate','unemployment_rate','wti_oil_price','wti_mom_pct'):
            r[k] = float(r[k]) if r.get(k) not in ('', None) else None
        r['is_cpi_missing'] = str(r.get('is_cpi_missing')).lower() == 'true'
    return rows

def fit_damped_ets(values):
    best = None
    for alpha in [i/20 for i in range(1,20)]:
        for beta in [i/50 for i in range(0,16)]:
            for phi in [0.80,0.85,0.90,0.95,0.98,1.0]:
                level, trend = values[0], values[1]-values[0]
                sse = 0.0; residuals=[]
                for y in values[1:]:
                    pred = level + phi*trend
                    err = y-pred; residuals.append(err); sse += err*err
                    new_level = alpha*y + (1-alpha)*(level+phi*trend)
                    trend = beta*(new_level-level) + (1-beta)*phi*trend
                    level = new_level
                if best is None or sse < best[0]:
                    best = (sse, alpha, beta, phi, level, trend, residuals)
    return best

def forecast(months=6):
    rows = load_rows()
    obs = [(r['date'], r['cpi_yoy_pct']) for r in rows if r['cpi_yoy_pct'] is not None]
    values = [v for _,v in obs]
    sse, alpha, beta, phi, level, trend, residuals = fit_damped_ets(values[-36:])
    sigma = math.sqrt(sum(e*e for e in residuals)/max(1,len(residuals)-1))
    last = date.fromisoformat(obs[-1][0]); out=[]
    for h in range(1, months+1):
        month_index = last.year*12 + (last.month-1) + h
        y, m = divmod(month_index, 12); m += 1
        damp = sum(phi**i for i in range(1,h+1))
        value = level + damp*trend
        margin = 1.96*sigma*math.sqrt(h)
        out.append({'month': f'{y}-{m:02d}', 'forecast_inflation_pct': round(value,2),
                    'lower_band_pct': round(value-margin,2), 'upper_band_pct': round(value+margin,2)})
    # 12-month backtest
    train, actual = values[-48:-12], values[-12:]
    _,_,_,bphi,blevel,btrend,_ = fit_damped_ets(train)
    preds=[blevel+sum(bphi**i for i in range(1,h+1))*btrend for h in range(1,13)]
    errors=[a-p for a,p in zip(actual,preds)]
    metrics={'mae':round(sum(abs(e) for e in errors)/len(errors),3),
             'rmse':round(math.sqrt(sum(e*e for e in errors)/len(errors)),3),
             'backtest_months':12}
    return {'model':'Damped-trend exponential smoothing','training_months':36,
            'parameters':{'alpha':alpha,'beta':beta,'phi':phi},'metrics':metrics,
            'forecast':out,'note':'Indicative forecast only. October 2025 CPI is missing, excluded and never estimated.'}

def summary():
    rows=load_rows(); valid=[r for r in rows if r['cpi'] is not None]; latest=valid[-1]
    infl=[r['cpi_yoy_pct'] for r in rows if r['cpi_yoy_pct'] is not None]
    peak=max((r for r in rows if r['cpi_yoy_pct'] is not None),key=lambda r:r['cpi_yoy_pct'])
    return {'records':len(rows),'cpi_observations':len(valid),'latest_month':latest['date'][:7],
            'latest_cpi':latest['cpi'],'latest_inflation_pct':latest['cpi_yoy_pct'],
            'average_inflation_pct':round(sum(infl)/len(infl),2),'peak_inflation_pct':peak['cpi_yoy_pct'],
            'peak_month':peak['date'][:7],'latest_fed_rate':latest['fed_funds_rate'],
            'latest_unemployment_pct':latest['unemployment_rate'],'latest_wti_oil_price':latest['wti_oil_price'],
            'missing_cpi_month':'2025-10','missing_reason':'BLS did not collect CPI during the U.S. government shutdown.'}
