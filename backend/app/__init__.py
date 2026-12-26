
from flask import Flask
from app.extensions import db, migrate, jwt
from app.config import Config


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    @app.route("/")
    def home():
        return {
            "message": "School Management System API",
            "status": "success"
        }

    @app.route("/health")
    def health_check():
        return {"status": "healthy"}

    return app
