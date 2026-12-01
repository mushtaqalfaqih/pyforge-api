from typing import Any, Dict, List, Optional

from app.models.item import Item


class ItemsService:
    def __init__(self, initial_items: Optional[List[Dict[str, Any]]] = None) -> None:
        raw_items = (
            initial_items
            if initial_items is not None
            else [
                {"id": 1, "name": "Clean Architecture Guide", "category": "backend"},
                {"id": 2, "name": "Async API Design", "category": "python"},
            ]
        )
        self._items: List[Item] = [
            Item(
                id=int(item["id"]),
                name=str(item["name"]),
                category=str(item["category"]),
            )
            for item in raw_items
        ]

    def list_items(
        self, category: Optional[str] = None, q: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        results = self._items

        if category is not None:
            normalized_category = category.strip().lower()
            if normalized_category:
                results = [
                    item
                    for item in results
                    if item.category.lower() == normalized_category
                ]

        if q is not None:
            normalized_q = q.strip().lower()
            if normalized_q:
                results = [
                    item
                    for item in results
                    if normalized_q in item.name.lower()
                    or normalized_q in item.category.lower()
                ]

        return [item.to_dict() for item in results]

    def get_item_by_id(self, item_id: int) -> Optional[Dict[str, Any]]:
        for item in self._items:
            if item.id == item_id:
                return item.to_dict()
        return None

    def create_item(self, name: str, category: str) -> Dict[str, Any]:
        next_id = max((item.id for item in self._items), default=0) + 1
        new_item = Item(id=next_id, name=name, category=category)
        self._items.append(new_item)
        return new_item.to_dict()

    def update_item(self, item_id: int, name: str, category: str) -> Optional[Dict[str, Any]]:
        for index, item in enumerate(self._items):
            if item.id == item_id:
                updated_item = Item(id=item.id, name=name, category=category)
                self._items[index] = updated_item
                return updated_item.to_dict()
        return None

    def delete_item(self, item_id: int) -> bool:
        for index, item in enumerate(self._items):
            if item.id == item_id:
                del self._items[index]
                return True
        return False


items_service = ItemsService()
