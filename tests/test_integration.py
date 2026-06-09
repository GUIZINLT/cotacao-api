from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_integracao_cotacao():

    response = client.get("/cotacao")

    assert response.status_code == 200

    dados = response.json()

    assert "moeda" in dados
    assert "valor" in dados