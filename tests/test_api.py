import unittest

from starlette.testclient import TestClient

from app.main import app


class APIRoutesTestCase(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_list_items(self):
        response = self.client.get("/items")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertGreaterEqual(data["count"], 2)
        self.assertGreaterEqual(len(data["items"]), 2)

    def test_list_items_filter_by_category(self):
        response = self.client.get("/items", params={"category": "python"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["items"][0]["category"], "python")

    def test_list_items_search_by_query(self):
        response = self.client.get("/items", params={"q": "Async"})
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["items"][0]["id"], 2)

    def test_get_existing_item(self):
        response = self.client.get("/items/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["id"], 1)

    def test_get_missing_item_returns_404(self):
        response = self.client.get("/items/999")
        self.assertEqual(response.status_code, 404)
        body = response.json()
        self.assertIn("error", body)
        self.assertEqual(body["error"]["status_code"], 404)
        self.assertEqual(body["error"]["detail"], "Not found")

    def test_create_item_and_fetch(self):
        payload = {"name": "New Architecture Note", "category": "architecture"}
        create_resp = self.client.post("/items", json=payload)
        self.assertEqual(create_resp.status_code, 201)
        created = create_resp.json()
        self.assertEqual(created["name"], "New Architecture Note")
        self.assertEqual(created["category"], "architecture")
        self.assertIn("id", created)

        fetch_resp = self.client.get(f"/items/{created['id']}")
        self.assertEqual(fetch_resp.status_code, 200)
        self.assertEqual(fetch_resp.json()["id"], created["id"])

    def test_create_item_invalid_payload_returns_400(self):
        response = self.client.post("/items", json={"name": ""})
        self.assertEqual(response.status_code, 400)
        body = response.json()
        self.assertIn("error", body)
        self.assertEqual(body["error"]["status_code"], 400)

    def test_update_item_success_not_found_and_invalid(self):
        created = self.client.post(
            "/items", json={"name": "Draft Item", "category": "draft"}
        ).json()
        item_id = created["id"]

        update_resp = self.client.put(
            f"/items/{item_id}",
            json={"name": "Published Item", "category": "architecture"},
        )
        self.assertEqual(update_resp.status_code, 200)
        self.assertEqual(update_resp.json()["name"], "Published Item")
        self.assertEqual(update_resp.json()["category"], "architecture")

        missing_resp = self.client.put(
            "/items/99999",
            json={"name": "Missing", "category": "none"},
        )
        self.assertEqual(missing_resp.status_code, 404)
        self.assertEqual(missing_resp.json()["error"]["status_code"], 404)

        invalid_resp = self.client.put(
            f"/items/{item_id}",
            json={"name": "   ", "category": "architecture"},
        )
        self.assertEqual(invalid_resp.status_code, 400)
        self.assertEqual(invalid_resp.json()["error"]["status_code"], 400)

    def test_delete_item_and_missing_returns_404(self):
        created = self.client.post(
            "/items", json={"name": "Temporary Item", "category": "temp"}
        ).json()
        delete_resp = self.client.delete(f"/items/{created['id']}")
        self.assertEqual(delete_resp.status_code, 204)

        get_after_delete = self.client.get(f"/items/{created['id']}")
        self.assertEqual(get_after_delete.status_code, 404)
        self.assertEqual(get_after_delete.json()["error"]["status_code"], 404)

        missing_delete = self.client.delete("/items/99999")
        self.assertEqual(missing_delete.status_code, 404)
        self.assertEqual(missing_delete.json()["error"]["status_code"], 404)


    def test_list_items_sorting_pagination_and_invalid_params(self):
        resp = self.client.get("/items", params={"sort_by": "id", "order": "desc", "limit": 1})
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertEqual(body["count"], 1)
        all_items = self.client.get("/items").json()["items"]
        expected_max_id = max(item["id"] for item in all_items)
        self.assertEqual(body["items"][0]["id"], expected_max_id)

        bad_resp = self.client.get("/items", params={"order": "invalid"})
        self.assertEqual(bad_resp.status_code, 400)
        self.assertEqual(bad_resp.json()["error"]["status_code"], 400)


if __name__ == "__main__":
    unittest.main()
