import pytest
from app.services.cotacao_service import buscar_cotacao

def test_erro_api(mocker):

    mock_get = mocker.patch("requests.get")

    mock_get.side_effect = Exception("Erro de conexão")

    with pytest.raises(Exception):
        buscar_cotacao()