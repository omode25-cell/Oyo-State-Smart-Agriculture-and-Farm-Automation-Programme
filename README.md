# Oyo State Smart Agriculture and Farm Automation Programme

A modular **app-in-an-app** platform foundation for agricultural production, farm automation, agricultural intelligence, processing, logistics, public programme oversight, investment/trade workflows and authorised external integrations.

## One-click cloud deployment

The repository includes a Render Blueprint at `render.yaml`.

**[Open the one-click Render deployment setup](https://dashboard.render.com/blueprint/new?repo=https://github.com/omode25-cell/Oyo-State-Smart-Agriculture-and-Farm-Automation-Programme)**

Review the proposed service, workspace, region and plan in Render, then select **Apply** to create it. The default Blueprint uses a free preview instance to avoid silently authorising paid compute; free instances may sleep when idle and are not suitable for an always-on production service. See [Cloud deployment guide](docs/CLOUD-DEPLOYMENT.md).

## Download the complete source ZIP

[Download the current source ZIP from GitHub](https://github.com/omode25-cell/Oyo-State-Smart-Agriculture-and-Farm-Automation-Programme/archive/refs/heads/main.zip)

A GitHub Actions workflow also builds a complete source ZIP artifact on every push: open [Actions](https://github.com/omode25-cell/Oyo-State-Smart-Agriculture-and-Farm-Automation-Programme/actions/workflows/source-package.yml) and download the artifact named `oyo-smart-agriculture-complete-source`. The archive excludes local secrets and development caches.

## Run locally with Docker

Requirements: Docker Engine and Docker Compose.

```bash
docker compose up --build
```

Open:
- Web application: http://localhost:8000
- API health: http://localhost:8000/api/v1/health
- API documentation: http://localhost:8000/docs\n- Platform capabilities: http://localhost:8000/api/v1/system/capabilities

Stop with `docker compose down`.

## Current repository status

The current foundation includes:
- Responsive application shell for mobile, tablet and desktop.
- Shared sidebar navigation, application launcher and ten module workspaces.
- FastAPI read-only API catalogue, health endpoint and explicit capability/safety status endpoint.\n- Live API health indicator, searchable app launcher, deep-link navigation and workflow specification panels.\n- Baseline security response headers and non-root container execution.
- Single Docker image that serves the web app and API together.
- Render Blueprint for one-click cloud provisioning.
- Docker Compose for local deployment.
- Automated API tests and source ZIP packaging.

**This is a deployable foundation, not a fully operational agricultural management system.** The module workspaces are not yet complete operational applications. Authentication, server-side authorisation, persistent farmer/farm records, GIS workflows, payments, live integrations, telemetry and equipment control are not yet connected.

## Application modules

1. Farm Management
2. Drone & Robotics
3. Smart Irrigation
4. Agricultural Intelligence
5. OAITE Exchange
6. Processing & Industry
7. Logistics & Marketplace
8. Government Command
9. Business Partnerships
10. Integration Centre

## Target architecture

See [Platform Architecture](docs/PLATFORM-ARCHITECTURE.md), [OT Safety and Integration](docs/OT-SAFETY-AND-INTEGRATION.md), and [Cloud Deployment](docs/CLOUD-DEPLOYMENT.md).

## Delivery and safety principles

- One identity and shared platform services; independent domain modules.
- Mobile-first user experience with desktop/tablet operational workspaces.
- API adapters only for systems with documented interfaces and authorised credentials.
- Edge control and physical safety remain independent of cloud availability.
- Demo financial records must never be presented as real balances or returns.
- OAITE real-money investment, custody, payment and regulated trading functionality remains disabled until required Nigerian legal, regulatory and licensed-partner arrangements are confirmed.
- Distinguish implemented, tested, connected and production-approved capabilities.

## Security and production readiness

Never commit secrets, API keys, device credentials, payment credentials or personal farmer records. Before production use, implement secure identity, role and tenant access controls, PostgreSQL persistence, migrations, backups and restore tests, audit logging, rate limiting, monitoring, privacy governance and authorised external integrations. Keep industrial device control behind secured edge gateways with local interlocks and physical emergency stops.
