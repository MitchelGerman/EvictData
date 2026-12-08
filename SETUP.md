# Setup

## Supported demo

The maintained local demonstration is the file-backed simplified application.

### Prerequisites

- Python 3.9 or newer
- `pip`
- A virtual environment

### Install and run

```bash
git clone https://github.com/MitchelGerman/EvictData.git
cd EvictData
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_app.py
```

Windows activation:

```powershell
.venv\Scripts\activate
```

The demo opens at `http://localhost:5000`.

## Optional environment configuration

Copy `.env.example` to `.env` when enabling optional integrations:

```bash
cp .env.example .env
```

Stripe keys and database settings are optional for the supported demo. Do not commit `.env` or real credentials.

## Demo behavior

- Eviction records are loaded from `eviction_data/evictions.json`.
- Reports are written under `reports/`.
- CSV uploads are written under `uploads/`.
- Timeline values are estimates defined in `simplified_app.py`.
- Running `run_app.py` seeds sample data when no local records exist.

## Tests

```bash
python -m pytest
```

The test suite uses Flask's test client and does not require PostgreSQL or live Stripe credentials.

## Full mode status

`app.py` contains a partial SQLAlchemy/Flask-Login implementation. It is not a supported production setup because migration, database, and several route modules are incomplete or absent. Do not use the migration commands below until a migration directory and complete route set exist.

The SQLite fallback in `eviction_timeline_calculator.py` is a separate application with its own routes and authentication model. It is not the demo launcher documented above.

## Troubleshooting

### Module not found

Activate the virtual environment and reinstall dependencies:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Unexpected port

The supported demo launcher explicitly serves port 5000. Stop any existing process using that port before retrying.

### No sample records

Start `run_app.py` once. If sample records are not created, verify write access to `eviction_data/`.

## Security

Eviction records can contain personal and financial information. Use synthetic demo data and review [SECURITY.md](SECURITY.md) before deploying or sharing sample data.
