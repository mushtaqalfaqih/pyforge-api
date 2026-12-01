import tempfile
import unittest
from pathlib import Path

from app.services.items_service import ItemsService


class ItemsServiceTestCase(unittest.TestCase):
    def setUp(self):
        self.service = ItemsService()

    def test_list_items_returns_initial_items(self):
        items = self.service.list_items()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]["id"], 1)

    def test_list_items_filters_by_category(self):
        filtered = self.service.list_items(category="PYTHON")
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]["id"], 2)

    def test_list_items_searches_by_query_and_combines_category(self):
        by_query = self.service.list_items(q="clean")
        self.assertEqual(len(by_query), 1)
        self.assertEqual(by_query[0]["id"], 1)

        combined = self.service.list_items(category="python", q="design")
        self.assertEqual(len(combined), 1)
        self.assertEqual(combined[0]["id"], 2)

    def test_get_item_by_id_found(self):
        item = self.service.get_item_by_id(2)
        self.assertIsNotNone(item)
        self.assertEqual(item["name"], "Async API Design")

    def test_get_item_by_id_not_found(self):
        self.assertIsNone(self.service.get_item_by_id(999))

    def test_create_item_assigns_next_id(self):
        created = self.service.create_item(name="Termux Workflow", category="devops")
        self.assertEqual(created["id"], 3)
        self.assertEqual(created["name"], "Termux Workflow")
        self.assertEqual(len(self.service.list_items()), 3)

    def test_update_item_found_and_missing(self):
        updated = self.service.update_item(2, name="Async API v2", category="backend")
        self.assertIsNotNone(updated)
        self.assertEqual(updated["id"], 2)
        self.assertEqual(updated["name"], "Async API v2")
        self.assertEqual(updated["category"], "backend")

        missing = self.service.update_item(999, name="Ghost", category="none")
        self.assertIsNone(missing)

    def test_delete_item_found_and_missing(self):
        self.assertTrue(self.service.delete_item(2))
        self.assertIsNone(self.service.get_item_by_id(2))
        self.assertFalse(self.service.delete_item(999))

    def test_json_persistence_create_update_and_delete(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            storage_file = Path(tmp_dir) / "items.json"
            service_a = ItemsService(storage_path=storage_file)
            created = service_a.create_item(name="Saved Item", category="storage")

            service_b = ItemsService(storage_path=storage_file)
            restored = service_b.get_item_by_id(created["id"])
            self.assertIsNotNone(restored)
            self.assertEqual(restored["name"], "Saved Item")

            service_b.update_item(
                created["id"], name="Updated Saved Item", category="storage"
            )
            service_c = ItemsService(storage_path=storage_file)
            self.assertEqual(
                service_c.get_item_by_id(created["id"])["name"], "Updated Saved Item"
            )

            self.assertTrue(service_c.delete_item(created["id"]))
            service_d = ItemsService(storage_path=storage_file)
            self.assertIsNone(service_d.get_item_by_id(created["id"]))


    def test_list_items_sorting_and_pagination(self):
        desc_ids = [item["id"] for item in self.service.list_items(sort_by="id", order="desc")]
        self.assertEqual(desc_ids, [2, 1])

        paginated = self.service.list_items(sort_by="id", order="desc", offset=1, limit=1)
        self.assertEqual([item["id"] for item in paginated], [1])


if __name__ == "__main__":
    unittest.main()
