# Deployment and Local Run

## Local setup

```powershell
cd superstore_data_analysis
python -m pip install -r backend/requirements.txt
python backend/preprocess.py
python backend/eda.py
python backend/business_analysis.py
python backend/visualizations.py
python backend/app.py
```

Open:

```text
http://127.0.0.1:5000
```

## API-only use

```text
http://127.0.0.1:5000/api/dashboard
http://127.0.0.1:5000/api/kpis
http://127.0.0.1:5000/api/health
```

## Production considerations

- Replace Flask development server with Waitress or Gunicorn.
- Disable Flask debug mode.
- Add HTTPS.
- Add authentication if deployed outside a trusted environment.
- Use environment variables for host and port settings.
- Automate preprocessing and report generation.
- Store processed data in a managed database for larger datasets.
