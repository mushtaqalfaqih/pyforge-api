from typing import Any, Dict, List, Optional


class ItemsService:
    def __init__(self, initial_items: Optional[List[Dict[str, Any]]] = None) -> None:
        self._items: List[Dict[str, Any]] = (
            [dict(item) for item in initial_items]
            if initial_items is not None
            else [
                {"id": 1, "name": "Clean Architecture Guide", "category": "backend"},
                {"id": 2, "name": "Async API Design", "category": "python"},
            ]
        )

    def list_items(self) -> List[Dict[str, Any]]:
        return [dict(item) for item in self._items]

    def get_item_by_id(self, item_id: int) -> Optional[Dict[str, Any]]:
        for item in self._items:
            if item["id"] == item_id:
                return dict(item)
        return None

    def create_item(self, name: str, category: str) -> Dict[str, Any]:
        next_id = max((item["id"] for item in self._items), default=0) + 1
        new_item = {"id": next_id, "name": name, "category": category}
        self._items.append(new_item)
        return dict(new_item)


items_service = ItemsService()
