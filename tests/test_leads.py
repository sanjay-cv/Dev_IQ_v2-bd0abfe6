import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_lead_capture_valid(monkeypatch):
    # Patch auth
    monkeypatch.setattr('backend.app.auth.get_current_user', lambda: {
        "userId": "u1", "role": "admin", "accountId": "acct001", "email": "admin@example.com", "enabled": True
    })
    payload = {
        "source": "webform",
        "accountId": "acct001",
        "contact": {"name": "Test User", "email": "testuser@example.com"},
        "data": {},
        "attachments": []
    }
    resp = client.post("/api/leads", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["leadId"]
    assert data["status"] == "Pending"
    assert data["contact"]["email"] == "testuser@example.com"

def test_lead_capture_missing_email(monkeypatch):
    monkeypatch.setattr('backend.app.auth.get_current_user', lambda: {
        "userId": "u1", "role": "admin", "accountId": "acct001", "email": "admin@example.com", "enabled": True
    })
    payload = {
        "source": "webform",
        "accountId": "acct001",
        "contact": {"name": "Test User", "email": ""},
        "data": {},
        "attachments": []
    }
    resp = client.post("/api/leads", json=payload)
    assert resp.status_code == 400
    assert "Email required" in resp.json()["error"]
