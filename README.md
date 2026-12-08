# EvictData

EvictData is a Flask demonstration for exploring eviction-case records, estimating timelines, importing CSV data, and generating local reports.

## Current status

The supported demo is the file-backed simplified application in `simplified_app.py`. It is intended for local development and demonstration, not production legal use.

| Area | Current status |
|---|---|
| Timeline calculator | Implemented in the simplified app |
| Eviction list/detail/update | Implemented with local JSON storage |
| CSV import | Implemented |
| JSON/report generation | Implemented locally |
| Stripe checkout | Present, requires test credentials and configuration |
| Authentication/database mode | Partial and not yet the supported quick-start |

Eviction timelines vary by jurisdiction. This software provides estimates only and does not provide legal advice.

## Quick start

Requires Python 3.9 or newer.

```bash
git clone https://github.com/MitchelGerman/EvictData.git
cd EvictData
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`. On Windows, use `.venv\Scripts\activate`.

Open `http://localhost:5000`.

Copy `.env.example` to `.env` only if you need optional Stripe or database configuration. The demo can run without `.env`.

## Usage examples

### Calculate a timeline

1. Open `/timeline_calculator`.
2. Enter a filing date or writ date.
3. Review the estimated service, court, judgment, writ, and eviction dates.

Example input:

```text
filing date: 2025-01-01
```

The simplified app applies the values in `AVERAGE_TIMELINES` in `simplified_app.py`; users must verify any result against current local law and court rules.

### Import and review eviction data

1. Open `/import`.
2. Upload a CSV file.
3. Review column mapping and preview.
4. Confirm the import.

No real eviction records are required for the demo. Do not upload confidential or production data to an untrusted environment.

### API smoke check

```bash
curl http://localhost:5000/api/health
curl http://localhost:5000/api/evictions
```

## Project structure

```text
app.py                          Full-mode Flask application; partial
eviction_timeline_calculator.py Separate SQLite/Stripe calculator
local_app.py                    Alternate local JSON entrypoint
simplified_app.py               Supported file-backed demo
run_app.py                      Demo launcher on port 5000
routes/                         Available full-mode blueprints
models/                         SQLAlchemy models
templates/                      Jinja templates
static/                         CSS and JavaScript assets
tests/                          Automated pytest coverage
docs/                           Architecture and implementation notes
```

## Architecture

The demo stores eviction records in `eviction_data/evictions.json` and creates JSON or Markdown-style reports in `reports/`. It uses Flask routes and Jinja templates, with CSV and data-processing helpers in `csv_import_tools.py` and timeline logic in `simplified_app.py`.

Full database and authentication work is only partially implemented. The repository does not currently guarantee a production-ready PostgreSQL deployment.

See [SETUP.md](SETUP.md) for setup details and [CONTRIBUTING.md](CONTRIBUTING.md) for development workflow.

## Contributing

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some feature'`)
5. Push to the branch (`git push origin feature/your-feature`)
6. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This software is for informational purposes only and does not constitute legal advice. Users should consult with an attorney for specific legal advice regarding eviction proceedings. 