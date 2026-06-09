import requests

from app.services.cotacao_service import buscar_cotacao

def test_timeout_api(mocker):

    mock_get = mocker.patch("requests.get")

    mock_get.side_effect = requests.exceptions.Timeout()

    resultado = buscar_cotacao()

    assert "erro" in resultado