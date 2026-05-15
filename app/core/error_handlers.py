from typing import Any

from flask import Flask, Response, jsonify, request

from app.core.exceptions import AppError


def error_payload(
    *,
    code: str,
    message: str,
    request_id: str | None = None,
    details: Any | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "ok": False,
        "error": {
            "code": code,
            "message": message,
        },
    }
    if details is not None:
        payload["error"]["details"] = details
    if request_id is not None:
        payload["request_id"] = request_id
    return payload


def handle_app_error(exc: AppError) -> Response:
    payload = error_payload(
        code=exc.code,
        message=exc.message,
        details=exc.details,
    )
    return jsonify(payload), exc.status_code


def handle_404(error: Any) -> Response:
    payload = error_payload(
        code="NOT_FOUND",
        message="Route not found",
        details={"path": request.path},
    )
    return jsonify(payload), 404


def handle_405(error: Any) -> Response:
    payload = error_payload(
        code="METHOD_NOT_ALLOWED",
        message="Method not allowed",
    )
    return jsonify(payload), 405


def handle_500(error: Any) -> Response:
    payload = error_payload(
        code="INTERNAL_SERVER_ERROR",
        message="Internal server error",
    )
    return jsonify(payload), 500


def register_error_handlers(app: Flask) -> None:
    app.register_error_handler(AppError, handle_app_error)
    app.register_error_handler(404, handle_404)
    app.register_error_handler(405, handle_405)
    app.register_error_handler(500, handle_500)
