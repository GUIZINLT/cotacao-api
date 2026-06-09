from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():

    response = client.get("/")

    assert response.status_code == 200

def test_cotacao():

    response = client.get("/cotacao")

    assert response.status_code == 200

    dados = response.json()

    assert "moeda" in dados
    assert "valor" in dados