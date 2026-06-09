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
## Cenários Testados

### Cenário 1
Consulta da API

Resultado esperado:
200 OK

### Cenário 2
Persistência no banco

Resultado esperado:
Registro salvo

### Cenário 3
Falha da API externa

Resultado esperado:
Mensagem de erro amigável

### Cenário 4
Integração completa

Resultado esperado:
Retorno da cotação e gravação no banco