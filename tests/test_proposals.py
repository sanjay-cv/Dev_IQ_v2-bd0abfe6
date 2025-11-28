import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_proposal_create(monkeypatch):
    monkeypatch.setattr('backend.app.auth.get_current_user', lambda: {
        "userId": "u1", "role": "admin", "accountId": "acct001", "email": "admin@example.com", "enabled": True
    })
    payload = {
        "opportunityId": "o789",
        "products": [{"productId": "p321", "quantity": 2, "unitPrice": 25000.0}],
        "terms": "Net 30"
    }
    resp = client.post("/api/proposals", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert data["proposalId"]
    assert data["status"] == "Draft"
    assert data["products"][0]["productId"] == "p321"
