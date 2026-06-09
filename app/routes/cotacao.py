from fastapi import APIRouter
from app.services.cotacao_service import buscar_cotacao

router = APIRouter()

@router.get("/cotacao")
def obter_cotacao():
    return buscar_cotacao()