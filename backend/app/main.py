"""Read-only API foundation for the Oyo Smart Agriculture platform.

No live farmer records, financial transactions, device commands or external connectors
are enabled in this foundation build.
"""
import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

app = FastAPI(
    title="Oyo Smart Agriculture Platform API",
    version="0.1.1",
    description="Modular API foundation. Demo catalogue only; no live integrations.",
)

origins = [
    x.strip()
    for x in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:8000,http://127.0.0.1:8000",
    ).split(",")
    if x.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin for origin in origins if origin != "*"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

MODULES = [
    {"id":"farm","name":"Farm Management","status":"scaffolded","description":"Farmer, farm, plot, crop and production records."},
    {"id":"robotics","name":"Drone & Robotics","status":"scaffolded","description":"Fleet, mission, inspection and machinery workflows."},
    {"id":"irrigation","name":"Smart Irrigation","status":"scaffolded","description":"Water assets, sensor telemetry and irrigation schedules."},
    {"id":"intelligence","name":"Agricultural Intelligence","status":"scaffolded","description":"Soil, weather, crop health and extension decision support."},
    {"id":"oaite","name":"OAITE Exchange","status":"sandbox_only","description":"Agricultural business opportunities and commodity trade workflows."},
    {"id":"industry","name":"Processing & Industry","status":"scaffolded","description":"Facilities, batches, quality and inventory."},
    {"id":"logistics","name":"Logistics & Marketplace","status":"scaffolded","description":"Listings, buyers, transport and fulfilment."},
    {"id":"government","name":"Government Command","status":"scaffolded","description":"Authorised programme monitoring and reporting."},
    {"id":"partners","name":"Business Partnerships","status":"scaffolded","description":"Organisation verification, proposals and contracts."},
    {"id":"integrations","name":"Integration Centre","status":"scaffolded","description":"API, webhook and OT connector registry."},
]

CONNECTOR_TYPES = [
    {"protocol":"REST","purpose":"Business system APIs","enabled":False},
    {"protocol":"Webhooks","purpose":"Event notifications","enabled":False},
    {"protocol":"MQTT","purpose":"IoT telemetry through a secured broker","enabled":False},
    {"protocol":"OPC UA","purpose":"Industrial interoperability through an edge gateway","enabled":False},
    {"protocol":"Modbus","purpose":"Legacy equipment through a protected site gateway","enabled":False},
]

@app.middleware("http")
async def security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response


@app.get("/api/v1/health", tags=["platform"])
def health():
    return {
        "status": "ok",
        "service": "oyo-smart-agriculture-api",
        "version": "0.1.1",
        "mode": "foundation",
    }

@app.get("/api/v1/system/capabilities", tags=["platform"])
def capabilities():
    return {
        "implemented": [
            "responsive_application_shell",
            "ten_module_catalogue",
            "application_search_and_navigation",
            "backend_health_check",
            "container_deployment",
        ],
        "not_yet_connected": [
            "authentication_and_role_authorization",
            "persistent_farmer_and_farm_records",
            "gis_and_mapping",
            "government_and_partner_apis",
            "iot_and_drone_telemetry",
            "equipment_commands",
            "payments_and_financial_ledger",
        ],
        "safety": {
            "physical_device_commands_enabled": False,
            "live_financial_transactions_enabled": False,
            "external_connectors_enabled": False,
        },
    }


@app.get("/api/v1/apps", tags=["platform"])
def list_apps():
    return {"items": MODULES, "count": len(MODULES), "data_mode": "catalogue_only"}

@app.get("/api/v1/apps/{module_id}", tags=["platform"])
def get_app(module_id: str):
    module = next((item for item in MODULES if item["id"] == module_id), None)
    if module is None:
        raise HTTPException(status_code=404, detail="Application module not found")
    return module

@app.get("/api/v1/integrations/protocols", tags=["integrations"])
def integration_protocols():
    return {
        "items": CONNECTOR_TYPES,
        "note": "Protocol catalogue only. No external systems or physical devices are connected.",
    }

# The production container copies the web entry point into /app/site.
# Keeping the static mount last ensures /api routes are handled by FastAPI first.
SITE_DIR = Path(__file__).resolve().parents[1] / "site"
if SITE_DIR.is_dir():
    app.mount("/", StaticFiles(directory=SITE_DIR, html=True), name="web")
