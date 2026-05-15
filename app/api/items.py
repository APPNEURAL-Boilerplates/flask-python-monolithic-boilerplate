from flask import Blueprint, jsonify, request

from app.core.exceptions import ValidationError
from app.schemas.item import CreateItemInput
from app.services.item_service import ItemService

items_bp = Blueprint("items", __name__)


def _get_service() -> ItemService:
    return ItemService()


@items_bp.route("", methods=["GET"])
def list_items() -> dict:
    return jsonify({"ok": True, "data": [_to_dict(i) for i in _get_service().list_items()]})


@items_bp.route("", methods=["POST"])
def create_item() -> tuple:
    data = request.get_json(silent=True) or {}
    try:
        input_data = CreateItemInput.model_validate(data)
    except Exception as exc:
        raise ValidationError("Invalid item payload", details=str(exc))
    item = _get_service().create_item(input_data)
    return jsonify({"ok": True, "data": _to_dict(item)}), 201


@items_bp.route("/<item_id>", methods=["GET"])
def get_item(item_id: str) -> dict:
    item = _get_service().get_item(item_id)
    return jsonify({"ok": True, "data": _to_dict(item)})


def _to_dict(item: CreateItemInput) -> dict:
    return {
        "id": item.id,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "created_at": item.created_at,
        "updated_at": item.updated_at,
    }
