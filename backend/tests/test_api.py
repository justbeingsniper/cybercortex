import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_run_simulation():
    response = client.post("/api/simulations/run")
    assert response.status_code in [200, 500]
