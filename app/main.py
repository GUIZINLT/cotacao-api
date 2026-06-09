from fastapi import FastAPI
from app.routes.cotacao import router
from app.database.database import engine
from app.models.db_model import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"mensagem": "API funcionando"}