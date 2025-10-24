from fastapi.testclient import TestClient
from app.main import app
from app.utils.sample_data import ensure_schema
ensure_schema()
client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
