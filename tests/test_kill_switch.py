import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_kill_switch(monkeypatch):
    monkeypatch.setattr('backend.app.auth.get_current_user', lambda: {
        "userId": "u1", "role": "admin", "accountId": "acct001", "email": "admin@example.com", "enabled": True
    })
    resp = client.post("/api/settings/kill-switch")
    assert resp.status_code == 200
    assert resp.json()["data"] == "All agent modules disabled"
    # Now agent invoke should fail
    resp2 = client.post("/api/agents/invoke", json={"task": "test"})
    assert resp2.status_code == 503
    assert "disabled" in resp2.json()["error"]
