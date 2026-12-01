PyForge API

<p align="center">
  <strong>A Modular, Test-Driven Python Backend API</strong>
  <br />
  Built with Starlette & Uvicorn. Engineered on Android using Termux.
</p><p align="center">
  <a href="https://github.com/mushtaqalfaqih/pyforge-api/actions">
    <img src="https://img.shields.io/github/actions/workflow/status/mushtaqalfaqih/pyforge-api/ci.yml?branch=main&style=for-the-badge&label=CI" alt="CI Status" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Starlette-ASGI-009688?style=for-the-badge" alt="Starlette" />
  <img src="https://img.shields.io/badge/Uvicorn-ASGI_Server-499848?style=for-the-badge" alt="Uvicorn" />
  <img src="https://img.shields.io/badge/Tests-21_Passed-2ea44f?style=for-the-badge" alt="Tests" />
  <img src="https://img.shields.io/badge/Platform-Android%20%7C%20Termux-3DDC84?style=for-the-badge&logo=android&logoColor=white" alt="Android" />
</p>---

Overview

PyForge API is a modular Python backend application designed around clean separation of concerns, predictable HTTP behavior, automated testing, and maintainable code.

The project provides a RESTful API for managing items through a complete CRUD lifecycle, with flexible querying, sorting, pagination, JSON-based persistence, and standardized error responses.

It is developed and tested in a mobile-first environment using Android and Termux, demonstrating a practical approach to professional software engineering without depending on a traditional desktop development setup.

Engineering Philosophy:

«Build with purpose. Design for maintainability. Test everything. Improve continuously.»

---

Table of Contents

- "Overview" (#overview)
- "Core Features" (#core-features)
- "Technology Stack" (#technology-stack)
- "Architecture" (#architecture)
- "Project Structure" (#project-structure)
- "API Reference" (#api-reference)
- "Querying and Pagination" (#querying-and-pagination)
- "Error Handling" (#error-handling)
- "Data Persistence" (#data-persistence)
- "Getting Started" (#getting-started)
- "Testing" (#testing)
- "Continuous Integration" (#continuous-integration)
- "Development Principles" (#development-principles)
- "Roadmap" (#roadmap)
- "Author" (#author)

---

Core Features

- Modular Architecture: Separation of API routing, service logic, and application initialization.
- Complete CRUD Operations: Create, retrieve, update, list, and delete resources.
- Input Validation: Consistent handling of invalid request data.
- Advanced Filtering: Filter items by category and search using query parameters.
- Dynamic Sorting: Sort records by supported fields in ascending or descending order.
- Pagination: Efficient result navigation using offset and limit.
- JSON Persistence: Optional file-based storage across application restarts.
- Standardized Errors: Consistent JSON error response structure.
- Automated Testing: Unit and integration testing using Python's unittest framework.
- Continuous Integration: Automated test execution through GitHub Actions.

---

Technology Stack

Technology| Purpose
Python 3.14| Core programming language
Starlette| ASGI web framework
Uvicorn| ASGI application server
unittest| Automated testing
HTTPX| HTTP testing client
Git| Version control
GitHub Actions| Continuous integration
JSON| Optional persistent storage
Termux| Android development environment

---

Architecture

PyForge API follows a modular, layered design intended to keep responsibilities separated and make future development easier.

                 HTTP Request
                      |
                      v
              +---------------+
              |   API Layer   |
              |  app/api/     |
              +---------------+
                      |
                      v
              +---------------+
              | Service Layer |
              | app/services/ |
              +---------------+
                      |
                      v
              +---------------+
              | Storage Layer |
              | JSON Storage  |
              +---------------+
                      |
                      v
                 HTTP Response

Architectural Responsibilities

1. API Layer

Responsible for:

- HTTP routing and endpoint definitions.
- Request handling.
- Input validation.
- HTTP status codes.
- Response serialization.

2. Service Layer

Responsible for:

- Business rules.
- Item management operations.
- Data processing.
- Separation of business logic from HTTP concerns.

3. Application Layer

Responsible for:

- Application initialization.
- Route registration.
- ASGI application configuration.

---

Project Structure

pyforge-api/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── api/
│   │   ├── health.py
│   │   └── items.py
│   │
│   ├── services/
│   │   └── items_service.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_api.py
│   └── test_items_service.py
│
├── .gitignore
└── README.md

---

API Reference

Base URL:

http://127.0.0.1:8000

Method| Endpoint| Description| Status
GET| "/"| Root service status| 200
GET| "/health"| Health check| 200
GET| "/items"| List items| 200 / 400
POST| "/items"| Create an item| 201 / 400
GET| "/items/{item_id}"| Retrieve an item| 200 / 404
PUT| "/items/{item_id}"| Update an item| 200 / 400 / 404
DELETE| "/items/{item_id}"| Delete an item| 204 / 404

Example: Health Check

GET /health

Expected response:

{
  "status": "ok"
}

Example: Create an Item

POST /items
Content-Type: application/json

{
  "name": "Advanced Python",
  "category": "programming"
}

Example: Retrieve an Item

GET /items/1

Example: Update an Item

PUT /items/1
Content-Type: application/json

{
  "name": "Professional Python",
  "category": "backend"
}

Example: Delete an Item

DELETE /items/1

---

Querying, Sorting & Pagination

The "GET /items" endpoint supports flexible data retrieval.

Parameter| Description
"category"| Filter by category
"q"| Search across item fields
"sort_by"| Sort by "id", "name", or "category"
"order"| Sorting direction: "asc" or "desc"
"offset"| Number of records to skip
"limit"| Maximum number of records

Combined Query Example

curl "http://127.0.0.1:8000/items?category=python&q=Async&sort_by=id&order=desc&offset=0&limit=5"

Example response:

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

---

Error Handling

PyForge API uses a unified JSON error structure.

Example:

{
  "error": {
    "status_code": 404,
    "detail": "Not found"
  }
}

Supported Error Responses

Status| Meaning
400| Invalid request
404| Resource not found
500| Internal server error

---

Data Persistence

PyForge API supports optional JSON-based persistence.

By default, the application can operate without persistent storage. To retain items across application restarts, configure the "PYFORGE_DATA_FILE" environment variable.

Example:

export PYFORGE_DATA_FILE=data/items.json

Start the server:

uvicorn app.main:app --host 127.0.0.1 --port 8000

The runtime data directory should remain excluded from version control.

---

Getting Started

Prerequisites

- Python 3.14 or compatible supported version.
- Git.
- pip.
- Android with Termux, or another Python development environment.

1. Clone the Repository

git clone git@github.com:mushtaqalfaqih/pyforge-api.git
cd pyforge-api

2. Create a Virtual Environment

python -m venv .venv

Activate it:

source .venv/bin/activate

3. Install Dependencies

Install the dependencies declared by the project:

pip install -r requirements.txt

If using a "pyproject.toml" installation configuration instead, follow its declared dependency instructions.

4. Run the Application

uvicorn app.main:app --host 127.0.0.1 --port 8000

Application URL:

http://127.0.0.1:8000

---

Testing

Testing is an essential part of the PyForge development workflow.

The project uses Python's built-in "unittest" framework alongside HTTP integration testing.

Run the complete test suite:

python -m unittest discover -s tests -v

Run tests in quiet mode:

python -m unittest discover -s tests -q

The current documented baseline is 21 passing tests.

---

Continuous Integration

GitHub Actions automatically executes the test suite when changes are pushed to the main branch or a pull request is opened, according to the configured workflow triggers.

Workflow location:

.github/workflows/ci.yml

The CI pipeline helps maintain code quality by verifying that changes do not break existing functionality.

CI Status: Check the badge at the top of this document.

---

Development Principles

PyForge API is developed with the following engineering principles:

- Separation of concerns.
- Readable and maintainable code.
- Explicit error handling.
- Test-driven improvements.
- Consistent API behavior.
- Small, meaningful Git commits.
- Documentation as part of development.
- Continuous integration and verification.

---

Roadmap

Planned areas for future development:

- [ ] Expand service-layer test coverage.
- [ ] Add additional API validation.
- [ ] Introduce database integration.
- [ ] Add PostgreSQL support.
- [ ] Introduce authentication and authorization.
- [ ] Add API versioning.
- [ ] Improve automated testing and coverage reporting.
- [ ] Add Docker support.
- [ ] Improve CI/CD workflows.

Roadmap items represent future goals and are not necessarily implemented features.

---

Author

Mushtaq Alfaqih

Python Backend Developer | Software Engineering Enthusiast

- GitHub: "@mushtaqalfaqih" (https://github.com/mushtaqalfaqih)
- Repository: "PyForge API" (https://github.com/mushtaqalfaqih/pyforge-api)

---

<p align="center">
  <strong>Built with Python. Driven by Engineering.</strong>
  <br />
  <sub>Build. Test. Refactor. Repeat.</sub>
</p>