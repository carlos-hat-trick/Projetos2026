import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import create_app
app = create_app()
from app.extensions import db
from app.services.seed_service import carregar_dados_demo

with app.app_context():
    db.create_all()
    carregar_dados_demo()
