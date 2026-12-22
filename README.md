# Oyo State Smart Agriculture and Farm Automation Programme

A modular **app-in-an-app** platform foundation for agricultural production, farm automation, investment and trade, processing, logistics, public programme oversight and authorised external integrations.

## Current repository status

The initial foundation is committed to `main`:

- Responsive application shell for mobile, tablet and desktop.
- Shared sidebar navigation and application launcher.
- Ten separate module workspaces.
- Clear demo/synthetic-data labels and no false live-data claims.
- Search-based application navigation.
- No third-party runtime dependencies.

**This is a foundation build, not a production backend.** It currently runs as a static web application. Authentication, server-side authorisation, database persistence, payments, live integrations, telemetry and operational equipment control have not yet been connected.

## Run locally

Open `index.html` in a modern browser, or serve the repository root with a static web server:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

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

See [docs/PLATFORM-ARCHITECTURE.md](docs/PLATFORM-ARCHITECTURE.md) and [docs/OT-SAFETY-AND-INTEGRATION.md](docs/OT-SAFETY-AND-INTEGRATION.md).

## Delivery principles

- One identity and shared platform services; independent domain modules.
- Mobile-first user experience with desktop/tablet operational workspaces.
- API adapters only for systems with documented interfaces and authorised credentials.
- Edge control and physical safety must remain independent of cloud availability.
- Demo financial records must never be presented as real balances or returns.
- OAITE real-money investment, custody, payment and regulated trading functionality must remain disabled until the required Nigerian legal, regulatory and licensed-partner arrangements are confirmed.
- Distinguish implemented, tested, connected and production-approved capabilities.

## Suggested next engineering milestones

1. Confirm product owners, user roles, workflows and data governance.
2. Establish backend, database, migrations, API specification and secure identity.
3. Implement the farmer/farm registry and GIS data model.
4. Implement the integration service and edge gateway protocol adapters.
5. Add audited OT telemetry and read-only device monitoring before any actuation.
6. Add role-based operational approvals and safety verification.
7. Build OAITE ledger and marketplace in a sandbox, with compliance gates before live funds.
8. Add automated tests, CI, observability, backups and deployment environments.

## Security

Never commit secrets, API keys, device credentials, payment credentials or personal farmer records to this repository. Use a managed secrets store and server-side access controls.
