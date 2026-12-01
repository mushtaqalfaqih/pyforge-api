# PyForge API

A clean, modular Python backend API built with **Starlette** and **Uvicorn**, developed on Android via **Termux** and tested with `unittest` and **GitHub Actions**.

## Endpoints

- `GET /` - Root status endpoint
- `GET /health` - Service health check
- `GET /items` - List items (optional `?category=`, `?q=`, `?sort_by=`, `?order=`, `?offset=`, `?limit=`)
- `POST /items` - Create a new item
- `GET /items/{item_id}` - Retrieve item by ID
- `PUT /items/{item_id}` - Update item by ID
- `DELETE /items/{item_id}` - Delete item by ID

## Persistence & Error Format

- Set `PYFORGE_DATA_FILE=data/items.json` to persist items across restarts.
- Errors return a unified JSON structure: `{"error": {"status_code": 404, "detail": "Not found"}}`.

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Run Server

```bash
PYFORGE_DATA_FILE=data/items.json uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
