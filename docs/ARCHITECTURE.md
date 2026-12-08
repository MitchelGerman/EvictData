# Architecture

## Supported demo

`run_app.py` seeds the file-backed demo and starts `simplified_app.py`. `simplified_app.py` owns:

- Flask routes
- Timeline constants
- JSON record loading and saving
- CSV import helpers
- Local report routes
- Health and eviction API routes
- Jinja template rendering

Data flow:

```text
run_app.py
  -> simplified_app.py
  -> eviction_data/evictions.json
  -> templates/
  <- Flask responses

CSV upload
  -> csv_import_tools.py
  -> preview / confirmed import
  -> eviction_data/evictions.json

Timeline request
  -> simplified_app.py
  -> AVERAGE_TIMELINES
  -> timeline_result.html
```

## Partial full application

`app.py` configures Flask-SQLAlchemy, Flask-Migrate, Flask-Login, Flask-JWT-Extended, and the route modules that exist in `routes/`. The repository does not contain several blueprints imported by earlier versions, and no migration directory is checked in.

As a result, `app.py` is an incomplete full-mode surface, not the verified quick-start.

## Separate calculator

`eviction_timeline_calculator.py` is a separate Flask/SQLite application with its own models and routes. It is not launched by `run_app.py`.

## External integrations

- Stripe is optional and requires environment configuration for checkout flows.
- PostgreSQL is used only by partial full-mode configuration.
- Email, AWS S3, Redis, and Celery dependencies may be named in environment examples but are not required by the supported demo.
