from app.services.cotacao_service import buscar_cotacao

def test_buscar_cotacao_mock(mocker):

    mock_response = {
        "rates": {
            "BRL": 5.50
        }
    }

    mock_get = mocker.patch("requests.get")

    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = mock_response

    resultado = buscar_cotacao()

    assert resultado["moeda"] == "USD"
    assert resultado["valor"] == 5.50