# API de Cotação

Projeto desenvolvido com FastAPI para consulta de cotação do dólar em relação ao real utilizando API externa.

## Tecnologias

- Python 3.13
- FastAPI
- Requests
- Pytest
- Pytest-Mock
- Uvicorn

## Instalação

```bash
pip install -r requirements.txt
```

## Executar

```bash
python -m uvicorn app.main:app --reload
```

## Documentação

Acesse:

http://127.0.0.1:8000/docs

## Endpoint

GET /cotacao

Exemplo de retorno:

```json
{
  "moeda": "USD",
  "valor": 5.47
}
```

## Testes

```bash
python -m pytest -v
```

## Cobertura

```bash
python -m pytest --cov=app
```