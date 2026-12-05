# Gujarat Weather Forecast Project

## Files
- `weather_project.ipynb` — Tasks 1 and 2: forecast collection, CSV export, geocoding and outdoor-day selection.
- `weather_brief.py` — Task 3: CSV summary and request-error handling.
- `README.md` — setup and run instructions.

## Requirements
- Python 3.9+
- Jupyter Notebook / JupyterLab
- `requests`

Install:
```bash
python -m pip install requests
```

## Run
1. Extract the ZIP.
2. Open `weather_project.ipynb` in Jupyter.
3. Run all cells from top to bottom. This creates:
   - `gujarat_forecast.csv`
   - `outdoor_days.json`
4. Run the script from a terminal in the same folder:
```bash
python weather_brief.py
```

The script reads `gujarat_forecast.csv`, prints the hottest city-day and wettest city, tests a valid Bhuj forecast request, and tests error handling using an intentionally unreachable `.invalid` host.

Live Open-Meteo API access and an internet connection are required to generate the forecast files. The forecast changes over time.
