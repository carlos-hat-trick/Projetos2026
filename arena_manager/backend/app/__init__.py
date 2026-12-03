import os
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from app.config import Config
from app.extensions import db, migrate, jwt

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    origins = [
        "http://localhost:3000",
        "https://frontend-woad-delta-20.vercel.app",
    ]
    configured_origin = os.getenv("FRONTEND_ORIGIN")
    if configured_origin:
        origins.append(configured_origin)
    CORS(app, resources={r"/api/*": {"origins": origins}})
    from app.models import entities
    from app.routes.api import api
    app.register_blueprint(api)

    @app.errorhandler(404)
    def not_found(_):
        return jsonify({"erro": "Rota não encontrada."}), 404

    @app.errorhandler(500)
    def server_error(_):
        db.session.rollback()
        return jsonify({"erro": "Erro interno do servidor."}), 500

    return app
