from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_app_catalogue_contains_ten_modules():
    response = client.get("/api/v1/apps")
    assert response.status_code == 200
    assert response.json()["count"] == 10


def test_unknown_module_returns_404():
    response = client.get("/api/v1/apps/not-a-module")
    assert response.status_code == 404


def test_integrations_are_disabled_by_default():
    response = client.get("/api/v1/integrations/protocols")
    assert response.status_code == 200
    assert all(item["enabled"] is False for item in response.json()["items"])


def test_capabilities_are_explicit_about_disabled_live_features():
    response = client.get("/api/v1/system/capabilities")
    assert response.status_code == 200
    data = response.json()
    assert "ten_module_catalogue" in data["implemented"]
    assert data["safety"]["physical_device_commands_enabled"] is False
    assert data["safety"]["live_financial_transactions_enabled"] is False


def test_security_headers_are_present():
    response = client.get("/api/v1/health")
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
