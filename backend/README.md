# Backend API foundation

## Run locally

```bash
cd backend
python -m venv .venv
# Activate the virtual environment for your operating system.
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API documentation is available at `http://127.0.0.1:8000/docs`.

## Run tests

From the `backend` directory:

```bash
pytest -q
```

## Current limitations

This API is intentionally read-only. It exposes the module catalogue, health status and supported integration protocol catalogue. It has no authentication provider, persistent database, farmer records, payment processing, live external connectors or device command endpoints. Do not expose it as a production API until identity, authorisation, rate limiting, audit logging, input validation and operational monitoring are implemented.
