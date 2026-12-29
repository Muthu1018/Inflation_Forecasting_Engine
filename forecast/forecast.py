import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.forecast_model import forecast
result = forecast(6)
out = Path(__file__).parent
(out/'forecast_output.json').write_text(json.dumps(result, indent=2))
with (out/'forecast_output.csv').open('w', newline='') as f:
    w=csv.DictWriter(f, fieldnames=result['forecast'][0].keys()); w.writeheader(); w.writerows(result['forecast'])
print(json.dumps(result, indent=2))
