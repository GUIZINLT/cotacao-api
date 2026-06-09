from sqlalchemy import Column, Integer, Float, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class CotacaoDB(Base):

    __tablename__ = "cotacoes"

    id = Column(Integer, primary_key=True)
    moeda = Column(String)
    valor = Column(Float)