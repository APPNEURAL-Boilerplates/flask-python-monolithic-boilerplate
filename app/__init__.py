from flask import Flask

from app.core.config import get_settings
from app.core.error_handlers import register_error_handlers
from app.api.health import health_bp
from app.api.items import items_bp


def create_app() -> Flask:
    settings = get_settings()
    app = Flask(settings.project_name)
    app.config["SECRET_KEY"] = settings.secret_key
    app.config["DEBUG"] = settings.debug

    register_error_handlers(app)

    app.register_blueprint(health_bp, url_prefix="/api/v1")
    app.register_blueprint(items_bp, url_prefix="/api/v1/items")

    @app.route("/")
    def index() -> dict:
        return {
            "ok": True,
            "service": settings.project_name,
            "message": "Flask monolithic API is running",
            "endpoints": {
                "health": "/api/v1/health",
                "ready": "/api/v1/ready",
                "items": "/api/v1/items"
            }
        }

    return app
