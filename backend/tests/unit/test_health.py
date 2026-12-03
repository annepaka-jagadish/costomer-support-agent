from fastapi.testclient import TestClient

from support_agent.main import app

client = TestClient(app)

def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"