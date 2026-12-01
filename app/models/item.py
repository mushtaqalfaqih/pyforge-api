from dataclasses import dataclass
from typing import Any, Dict


@dataclass(frozen=True)
class Item:
    id: int
    name: str
    category: str

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
        }
