# Platform Architecture

## 1. Product shape: one platform, many applications

The product is an app-in-an-app ecosystem. Users enter through one responsive shell and open domain applications using shared identity, navigation, notifications, audit services and integration infrastructure.

### Domain applications

| Application | Core responsibility |
|---|---|
| Farm Management | Farmer, cooperative, farm, plot, crop and production records |
| Drone & Robotics | Fleet, mission, inspection, equipment and work-order management |
| Smart Irrigation | Water assets, sensor readings, irrigation schedules and maintenance |
| Agricultural Intelligence | Soil, weather, crop health, advisory and extension workflows |
| OAITE Exchange | Agricultural business opportunities, commodity trading and transparent records |
| Processing & Industry | Facilities, batches, quality, traceability and inventory |
| Logistics & Marketplace | Listings, buyers, transport, warehouse and fulfilment |
| Government Command | Programme portfolio, geographic coverage, outputs and reporting |
| Business Partnerships | Organisation verification, proposals, suppliers and contracts |
| Integration Centre | API connectors, webhooks, IoT gateways, data mapping and sync health |

## 2. Logical layers

1. **Experience layer:** responsive web shell; installable PWA/native clients can be added later. Interfaces are adapted for farmers, field officers, business operators, engineers and authorised government users.
2. **Identity and access layer:** central identity provider, MFA for privileged roles, role-based and attribute-based access, tenant/organisation boundaries, session management and consent.
3. **Domain services:** independently versioned modules with explicit ownership of their business rules and data.
4. **Integration layer:** API gateway, connector registry, webhook delivery, event bus, protocol adapters, retries, dead-letter handling and reconciliation.
5. **Data layer:** relational transactional store, object storage for documents and imagery, geospatial extension/indexes, time-series telemetry store and analytics warehouse.
6. **Edge/OT layer:** site gateways, protocol translation, local buffering, device identity, command policy enforcement and local fail-safe operation.
7. **Operations layer:** central logs, metrics, traces, alerting, backups, disaster recovery and audit evidence.

## 3. Data boundaries

- Farmer identity and sensitive personal data are access-controlled and minimised.
- Geospatial farm and infrastructure data have explicit ownership, accuracy and sharing rules.
- Telemetry is timestamped, sourced, unit-labelled and associated with a registered device.
- Investment and trade records use immutable event history and a reconciled double-entry ledger.
- Public dashboards expose aggregated or approved information, not private personal records.
- External integrations use scoped service identities and least-privilege credentials.

## 4. API and event conventions

- REST/JSON for synchronous business APIs.
- Webhooks for external event notification, with signature verification and replay protection.
- MQTT for IoT telemetry through controlled brokers and registered device identities.
- OPC UA and Modbus adapters run at the edge where appropriate; do not expose industrial protocols directly to the public internet.
- Events carry unique IDs, schema versions, timestamps, producer identity and correlation IDs.
- APIs are versioned; breaking changes require migration plans.

## 5. Deployment shape

Recommended environments: local development, shared staging, OT test bench and production. Production should use managed identity, managed database, encrypted object storage, secrets management, network segmentation, backups, monitoring and a documented recovery plan.

## 6. Build sequence

Start with the platform shell and domain boundaries; then secure identity and backend persistence; then farmer/farm records and GIS; then read-only OT telemetry; then approved command workflows; then trade/investment capabilities after legal and partner gates. Avoid coupling the browser directly to devices or regulated financial systems.
