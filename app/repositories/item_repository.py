from datetime import datetime, timezone
from typing import ClassVar
from uuid import uuid4

from app.schemas.item import CreateItemInput, ItemOutput


class ItemRepository:
    _instance: ClassVar["ItemRepository | None"] = None
    _items: ClassVar[dict[str, ItemOutput]] = {}

    def __new__(cls) -> "ItemRepository":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def find_all(self) -> list[ItemOutput]:
        return list(self._items.values())

    def find_by_id(self, item_id: str) -> ItemOutput | None:
        return self._items.get(item_id)

    def create(self, data: CreateItemInput) -> ItemOutput:
        now = datetime.now(timezone.utc).isoformat()
        item = ItemOutput(
            id=str(uuid4()),
            name=data.name,
            description=data.description,
            price=data.price,
            created_at=now,
            updated_at=now,
        )
        self._items[item.id] = item
        return item

    def clear(self) -> None:
        self._items.clear()


def get_item_repository() -> ItemRepository:
    return ItemRepository()
