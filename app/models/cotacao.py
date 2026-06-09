from pydantic import BaseModel

class CotacaoResponse(BaseModel):
    moeda: str
    valor: float