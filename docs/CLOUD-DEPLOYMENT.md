# Cloud deployment and complete source package

## One-click Render deployment

The repository includes a Render Blueprint at `render.yaml`. Open:

https://dashboard.render.com/blueprint/new?repo=https://github.com/omode25-cell/Oyo-State-Smart-Agriculture-and-Farm-Automation-Programme

1. Sign in to Render and connect the GitHub repository if prompted.
2. Review the Blueprint. It creates one Docker web service named `oyo-smart-agriculture-platform`.
3. Confirm the selected workspace, region, instance plan and any displayed costs.
4. Click **Apply** to create and deploy the service.
5. Open the service URL and verify `/api/v1/health` and `/docs`.

The Blueprint uses a free preview instance to avoid silently authorising paid compute. Free instances can sleep when idle and are not an always-on production configuration. No database is provisioned by this preview Blueprint. Upgrade the service and add a managed database only after load, availability, security, backup and budget requirements are approved.

## Run the full current repository locally with Docker

Requirements: Docker Engine and Docker Compose.

```bash
docker compose up --build
```

Open http://localhost:8000 for the web application and http://localhost:8000/docs for the API. Stop with:

```bash
docker compose down
```

## Run without Docker

```bash
cd backend
python -m venv .venv
# Activate the environment for your operating system.
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The static app is served by the same API container in the cloud build. The API health endpoint is `/api/v1/health`.

## Current functionality boundary

This package deploys the existing application shell and read-only API foundation. The ten app areas are navigable module workspaces, not yet complete operational applications. The current backend has no login, role enforcement, farmer/farm persistence, GIS database, payment or investment ledger, live government API, external partner connection, drone control, irrigation actuation or equipment command channel.

No database is provisioned by this first Blueprint because the current API does not yet persist application data. Adding an unused paid database would create cost without delivering functionality. The database, identity provider, audit trail, backup policy and data migration layer must be implemented and tested before real farmer or government records are entered.

## Production readiness gates

Before handling real users or sensitive data:
- Implement authentication, MFA where appropriate, role and tenant authorization, session controls and account recovery.
- Add PostgreSQL models, migrations, backups, restore tests and data retention rules.
- Add request validation, rate limits, CSRF protections where applicable, secure headers, audit logging and alerting.
- Review privacy, consent, data-sharing agreements and government system authorisations.
- Integrate external services only through documented, authorised APIs.
- Keep drone/robot/PLC safety interlocks and emergency stops local; begin with read-only telemetry and edge gateways.
- Keep OAITE money movement and regulated investment/trading disabled until legal, regulatory and licensed-provider approvals are verified.

## ZIP package

A complete source archive should include the whole repository, including hidden deployment files such as `.github/`, `.dockerignore`, `.gitignore`, and `render.yaml`. Do not include `.env`, API keys, credentials, local virtual environments or production data.
