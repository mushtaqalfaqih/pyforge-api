import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

from app.models.item import Item


class ItemsService:
    def __init__(
        self,
        initial_items: Optional[List[Dict[str, Any]]] = None,
        storage_path: Optional[Union[str, Path]] = None,
    ) -> None:
        self._storage_path: Optional[Path] = (
            Path(storage_path) if storage_path is not None else None
        )

        if self._storage_path is not None and self._storage_path.exists():
            loaded = json.loads(self._storage_path.read_text(encoding="utf-8"))
            raw_items = loaded if isinstance(loaded, list) else []
        elif initial_items is not None:
            raw_items = initial_items
        else:
            raw_items = [
                {"id": 1, "name": "Clean Architecture Guide", "category": "backend"},
                {"id": 2, "name": "Async API Design", "category": "python"},
            ]

        self._items: List[Item] = [
            Item(
                id=int(item["id"]),
                name=str(item["name"]),
                category=str(item["category"]),
            )
            for item in raw_items
        ]

        if self._storage_path is not None and not self._storage_path.exists():
            self._persist()

    def _persist(self) -> None:
        if self._storage_path is None:
            return
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        payload = [item.to_dict() for item in self._items]
        self._storage_path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def list_items(
        self,
        category: Optional[str] = None,
        q: Optional[str] = None,
        sort_by: str = "id",
        order: str = "asc",
        offset: int = 0,
        limit: Optional[int] = None,
    ) -> List[Dict[str, Any]]:
        allowed_sort_fields = {"id", "name", "category"}
        if sort_by not in allowed_sort_fields:
            raise ValueError(f"Invalid sort_by field: {sort_by}")

        normalized_order = order.strip().lower()
        if normalized_order not in {"asc", "desc"}:
            raise ValueError(f"Invalid order direction: {order}")

        if offset < 0:
            raise ValueError("offset must be a non-negative integer")

        if limit is not None and limit < 1:
            raise ValueError("limit must be a positive integer")

        results = list(self._items)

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

        reverse = normalized_order == "desc"
        if sort_by == "id":
            results.sort(key=lambda item: item.id, reverse=reverse)
        elif sort_by == "name":
            results.sort(key=lambda item: item.name.lower(), reverse=reverse)
        elif sort_by == "category":
            results.sort(key=lambda item: item.category.lower(), reverse=reverse)

        if offset:
            results = results[offset:]
        if limit is not None:
            results = results[:limit]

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
        self._persist()
        return new_item.to_dict()

    def update_item(self, item_id: int, name: str, category: str) -> Optional[Dict[str, Any]]:
        for index, item in enumerate(self._items):
            if item.id == item_id:
                updated_item = Item(id=item.id, name=name, category=category)
                self._items[index] = updated_item
                self._persist()
                return updated_item.to_dict()
        return None

    def delete_item(self, item_id: int) -> bool:
        for index, item in enumerate(self._items):
            if item.id == item_id:
                del self._items[index]
                self._persist()
                return True
        return False


import os


items_service = ItemsService(storage_path=os.getenv("PYFORGE_DATA_FILE"))
