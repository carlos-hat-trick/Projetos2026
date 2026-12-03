import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "arena-manager-development-secret-change-me")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "arena-manager-development-jwt-secret-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:////tmp/arena_manager.db" if os.getenv("VERCEL") else "sqlite:///arena_manager.db",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_ACCESS_TOKEN_EXPIRES = 60 * 60 * 8
