from fastapi.testclient import TestClient
from app.main import app
 
client = TestClient(app)
 
 
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
 
 
def test_root():
    response = client.get("/")
    assert response.status_code == 200
 
 
def test_research_rejects_short_query():
    response = client.post(
        "/research",
        json={"query": "AI"}
    )
    assert response.status_code == 422
 
 
def test_research_requires_query():
    response = client.post("/research", json={})
    assert response.status_code == 422
