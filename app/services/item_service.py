from app.core.exceptions import NotFoundError
from app.repositories.item_repository import ItemRepository, get_item_repository
from app.schemas.item import CreateItemInput, ItemOutput


class ItemService:
    def __init__(self, repository: ItemRepository | None = None) -> None:
        self.repository = repository or get_item_repository()

    def list_items(self) -> list[ItemOutput]:
        return self.repository.find_all()

    def get_item(self, item_id: str) -> ItemOutput:
        item = self.repository.find_by_id(item_id)
        if item is None:
            raise NotFoundError("Item not found", details={"id": item_id})
        return item

    def create_item(self, data: CreateItemInput) -> ItemOutput:
        return self.repository.create(data)
