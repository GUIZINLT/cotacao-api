from app.database.database import SessionLocal
from app.models.db_model import CotacaoDB

def test_salvar_banco():

    db = SessionLocal()

    registro = CotacaoDB(
        moeda="USD",
        valor=5.50
    )

    db.add(registro)
    db.commit()

    consulta = db.query(CotacaoDB).first()

    assert consulta is not None

    db.close()