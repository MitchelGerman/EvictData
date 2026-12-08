import pytest

import simplified_app


@pytest.fixture(autouse=True)
def eviction_database(monkeypatch):
    monkeypatch.setattr(simplified_app, "EVICTIONS_DB", [])


@pytest.fixture
def client():
    simplified_app.app.config.update(TESTING=True)
    return simplified_app.app.test_client()


def test_health_endpoint(client):
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_timeline_requires_a_date(client):
    response = client.post("/calculate", data={})

    assert response.status_code == 200
    assert b"Please provide at least one date" in response.data


def test_timeline_calculation_from_filing_date(client):
    response = client.post(
        "/calculate",
        data={"filing_date": "2025-01-01", "writ_date": ""},
    )

    assert response.status_code == 200
    assert b"2025-01-01" in response.data
    assert b"2025-02-08" in response.data


def test_evictions_api_isolated_from_file_storage(client, monkeypatch):
    records = [{"id": "1", "tenant_name": "Sample Tenant"}]
    monkeypatch.setattr(simplified_app, "load_evictions", lambda: None)
    monkeypatch.setattr(simplified_app, "EVICTIONS_DB", records)

    response = client.get("/api/evictions")

    assert response.status_code == 200
    assert response.get_json() == records


def test_eviction_api_returns_404_for_unknown_record(client, monkeypatch):
    monkeypatch.setattr(simplified_app, "load_evictions", lambda: None)
    monkeypatch.setattr(simplified_app, "EVICTIONS_DB", [])

    response = client.get("/api/eviction/missing")

    assert response.status_code == 404
