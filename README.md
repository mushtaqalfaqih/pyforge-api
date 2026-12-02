<div align="center">

# PyForge API

**A modular, test-driven REST API built with Starlette, engineered entirely on Android with Termux.**

<br />

[![CI](https://img.shields.io/github/actions/workflow/status/mushtaqalfaqih/pyforge-api/tests.yml?branch=main&style=for-the-badge&label=CI)](https://github.com/mushtaqalfaqih/pyforge-api/actions)
![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Starlette](https://img.shields.io/badge/Starlette-ASGI-009688?style=for-the-badge)
![Uvicorn](https://img.shields.io/badge/Uvicorn-Server-499848?style=for-the-badge)
![Tests](https://img.shields.io/badge/Tests-21%20Passing-2ea44f?style=for-the-badge)
![Android](https://img.shields.io/badge/Built%20on-Android%20%7C%20Termux-3DDC84?style=for-the-badge&logo=android&logoColor=white)

<br />

[Quick Start](#quick-start) &nbsp;•&nbsp; [Architecture](#architecture) &nbsp;•&nbsp; [API Reference](#api-reference) &nbsp;•&nbsp; [Testing](#testing) &nbsp;•&nbsp; [Roadmap](#roadmap)

</div>

---

## Overview

**PyForge API** is a modular Python REST API for managing items through a complete CRUD lifecycle. It is designed around clean separation of concerns, predictable HTTP behavior, automated testing, and code that stays easy to maintain as it grows.

Every request flows through well-defined layers, every error comes back in the same JSON shape, and every behavior is covered by tests that run automatically on each push.

> [!NOTE]
> The entire project is developed, tested, and versioned from a phone, using Android and Termux. No desktop required.

> *"Build with purpose. Design for maintainability. Test everything. Improve continuously."*

---

## Highlights

| | Feature | Details |
|---|---|---|
| 🧩 | **Modular architecture** | API, service, model, and application layers kept separate |
| 🔁 | **Full CRUD** | Create, retrieve, update, list, and delete items |
| ✅ | **Input validation** | `name` and `category` are required, non-empty strings |
| 🔎 | **Search and filtering** | Case-insensitive search across names and categories, plus category filter |
| ↕️ | **Sorting** | By `id`, `name`, or `category`, ascending or descending |
| 📄 | **Pagination** | Offset and limit based |
| 💾 | **Optional persistence** | JSON file storage enabled with one environment variable |
| 🚨 | **Consistent errors** | One unified JSON error structure for every failure |
| 🧪 | **Automated tests** | 21 unit and API tests with `unittest` |
| ⚙️ | **Continuous integration** | GitHub Actions runs the suite on every push and pull request |

---

## Quick Start

```bash
# 1. Clone
git clone https://github.com/mushtaqalfaqih/pyforge-api.git
cd pyforge-api

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate

# 3. Install the project with development dependencies
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"

# 4. Run the server
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Then try it:

```bash
curl http://127.0.0.1:8000/health
```

```json
{ "status": "ok" }
```

> [!TIP]
> Requirements: **Python 3.12+**, **Git**, and **pip**.

---

## Architecture

```mermaid
flowchart LR
    C([Client]) -->|HTTP request| A

    subgraph PyForge API
        A["API Layer<br/><sub>app/api</sub>"] --> S["Service Layer<br/><sub>app/services</sub>"]
        S --> M["Model Layer<br/><sub>app/models</sub>"]
        S <-.->|optional| J[("JSON file<br/><sub>PYFORGE_DATA_FILE</sub>")]
    end

    A -->|JSON response| C
```

| Layer | Responsibility |
|---|---|
| **API Layer** | HTTP routing, request handling, input validation, status codes, JSON responses |
| **Service Layer** | Item management, filtering, sorting, pagination, and persistence |
| **Model Layer** | Defines the item data structure |
| **Application Layer** | Route registration, exception handling, and ASGI configuration |

Business logic never touches HTTP details, and HTTP handlers never touch storage. That boundary is what keeps each part independently testable.

### Project Structure

```text
pyforge-api/
├── .github/
│   └── workflows/
│       └── tests.yml          # CI pipeline
├── app/
│   ├── api/
│   │   ├── health.py          # Root and health endpoints
│   │   └── items.py           # Items endpoints
│   ├── models/
│   │   └── item.py            # Item data structure
│   ├── services/
│   │   └── items_service.py   # Business logic and persistence
│   └── main.py                # Application entry point
├── tests/
│   ├── __init__.py
│   ├── test_api.py            # HTTP integration tests
│   └── test_items_service.py  # Service-layer tests
├── .gitignore
├── pyproject.toml
└── README.md
```

---

## API Reference

**Base URL:** `http://127.0.0.1:8000`

| Method | Endpoint | Description | Success | Errors |
|:---:|---|---|:---:|:---:|
| `GET` | `/` | Application information | `200` | |
| `GET` | `/health` | Health check | `200` | |
| `GET` | `/items` | List items | `200` | `400` |
| `POST` | `/items` | Create an item | `201` | `400` |
| `GET` | `/items/{item_id}` | Retrieve an item | `200` | `404` |
| `PUT` | `/items/{item_id}` | Update an item | `200` | `400` `404` |
| `DELETE` | `/items/{item_id}` | Delete an item | `204` | `404` |

An item has three fields: `id`, `name`, and `category`. The `item_id` path parameter must be an integer.

<details>
<summary><b>Create an item</b></summary>

<br />

```bash
curl -X POST http://127.0.0.1:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Advanced Python", "category": "programming"}'
```

Returns `201 Created` with the new item. Both `name` and `category` are required non-empty strings.

</details>

<details>
<summary><b>Retrieve an item</b></summary>

<br />

```bash
curl http://127.0.0.1:8000/items/1
```

</details>

<details>
<summary><b>Update an item</b></summary>

<br />

```bash
curl -X PUT http://127.0.0.1:8000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name": "Professional Python", "category": "backend"}'
```

</details>

<details>
<summary><b>Delete an item</b></summary>

<br />

```bash
curl -X DELETE http://127.0.0.1:8000/items/1
```

A successful deletion returns `204 No Content` with an empty body.

</details>

### Querying, Sorting, and Pagination

`GET /items` accepts the following query parameters, and they can be combined freely.

| Parameter | Description | Default |
|---|---|---|
| `category` | Filter by category (case-insensitive) | no filter |
| `q` | Search across item names and categories | no search |
| `sort_by` | Sort field: `id`, `name`, or `category` | `id` |
| `order` | Sort direction: `asc` or `desc` | `asc` |
| `offset` | Number of results to skip | `0` |
| `limit` | Maximum number of results to return | no limit |

**Combined example**

```bash
curl "http://127.0.0.1:8000/items?category=python&q=Async&sort_by=id&order=desc&offset=0&limit=5"
```

```json
{
  "items": [
    {
      "id": 2,
      "name": "Async API Design",
      "category": "python"
    }
  ],
  "count": 1
}
```

> [!IMPORTANT]
> `count` is the number of items **returned in this response**, after filtering and pagination. It is not the total number of items in storage.

Invalid sort fields, sort directions, or pagination values return `400 Bad Request`.

### Error Handling

Every error, from any endpoint, uses the same structure:

```json
{
  "error": {
    "status_code": 404,
    "detail": "Item not found"
  }
}
```

| Status | Meaning |
|:---:|---|
| `200` | Request completed successfully |
| `201` | Resource created |
| `204` | Resource deleted successfully |
| `400` | Invalid request or input |
| `404` | Resource not found |

---

## Data Persistence

By default, PyForge API starts with sample items and keeps all changes **in memory**.

To keep data across restarts, point the `PYFORGE_DATA_FILE` environment variable at a JSON file before starting the server:

```bash
export PYFORGE_DATA_FILE=data/items.json
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

- If the file exists, the service loads its data.
- If the file does not exist, the service initializes the default items and creates it.
- Every create, update, and delete is saved to the file.

> [!NOTE]
> The `data/` directory is excluded from version control.

---

## Testing

```bash
# Verbose
python -m unittest discover -s tests -v

# Quiet
python -m unittest discover -s tests -q
```

The suite contains **21 tests** covering both HTTP behavior (`tests/test_api.py`) and service logic (`tests/test_items_service.py`).

---

## Continuous Integration

GitHub Actions runs the full test suite whenever code is pushed to `main` or a pull request targets `main`. The workflow installs the project with its development dependencies, then runs the tests.

```text
.github/workflows/tests.yml
```

Check the CI badge at the top of this page for the current status.

---

## Built on Android

PyForge API is proof that serious backend engineering does not need a traditional workstation. Everything here was written, tested, committed, and pushed from a phone using [Termux](https://termux.dev).

```bash
pkg update && pkg install python git
```

From there, follow the [Quick Start](#quick-start) exactly as on any other machine.

---

## Roadmap

> [!NOTE]
> These are planned goals, not implemented features.

- [ ] Expand service-layer test coverage
- [ ] Add further API validation
- [ ] Introduce database integration
- [ ] Add PostgreSQL support
- [ ] Add authentication and authorization
- [ ] Add API versioning
- [ ] Add coverage reporting
- [ ] Add Docker support
- [ ] Improve CI/CD workflows

---

## Development Principles

- Separation of concerns
- Readable, maintainable code
- Explicit error handling
- Test-driven improvements
- Consistent API behavior
- Small, meaningful Git commits
- Documentation as part of development

---

## Author

**Mushtaq Alfaqih**
Python Backend Developer | Software Engineering Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-@mushtaqalfaqih-181717?style=for-the-badge&logo=github)](https://github.com/mushtaqalfaqih)
[![Repository](https://img.shields.io/badge/Repo-pyforge--api-0969DA?style=for-the-badge&logo=github)](https://github.com/mushtaqalfaqih/pyforge-api)

<div align="center">

<br />

**Built with Python. Driven by Engineering.**
<br />
<sub>Build. Test. Refactor. Repeat.</sub>

</div>