from fastapi.testclient import TestClient
from app.main import app
from app.utils.sample_data import ensure_schema
ensure_schema()
client = TestClient(app)

def test_signup_login():
    # signup
    r = client.post("/auth/signup", json={"email":"user1@example.com","password":"secret123"})
    assert r.status_code in (200,400)  # run twice ok
    # login
    r = client.post("/auth/login", json={"email":"user1@example.com","password":"secret123"})
    assert r.status_code == 200
    token = r.json()["access_token"]
    assert token
