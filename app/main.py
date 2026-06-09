from fastapi import FastAPI
from app.routes.cotacao import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"mensagem": "API funcionando"}