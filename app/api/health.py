from flask import Blueprint, jsonify

from app.core.config import get_settings

health_bp = Blueprint("health", __name__)
settings = get_settings()


@health_bp.route("/health")
def health() -> dict:
    return jsonify({
        "ok": True,
        "status": "healthy",
        "service": settings.project_name,
        "version": settings.version,
        "environment": settings.environment,
        "timestamp": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
    })


@health_bp.route("/ready")
def ready() -> dict:
    return jsonify({
        "ok": True,
        "status": "ready",
        "service": settings.project_name,
        "timestamp": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()
    })
