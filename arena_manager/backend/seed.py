from app import create_app
from app.extensions import db
from app.services.seed_service import carregar_dados_demo

app = create_app()
with app.app_context():
    db.create_all()
    carregar_dados_demo()
    print("Dados demonstrativos carregados.")
