# 📚 FastAPI Library Record System

> **Use Case Scenario:** This Library Management API serves as a clean, production-pattern blueprint that demonstrates how to build lightweight, type-safe RESTful services — taking developers from simple JSON file-persistence prototypes (*Beginner*) to modular `APIRouter` microservice architectures with field aliasing and dynamic partial updating (*Pro*).

---

## ⚡ What is FastAPI?

**FastAPI** is a modern, high-performance web framework for building APIs with Python based on standard Python type hints. Built on top of **Starlette** (for web routing and async capabilities) and **Pydantic** (for data validation and serialization), FastAPI offers near-Go/NodeJS performance while maintaining Python's developer velocity.

### How FastAPI Fits Into Modern Architectures

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                             FASTAPI ECOSYSTEM                               │
└─────────────────────────────────────────────────────────────────────────────┘
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         ▼                             ▼                             ▼
  ┌──────────────┐              ┌──────────────┐              ┌──────────────┐
  │  REST APIs   │              │ Microservices│              │ GraphQL / WS │
  ├──────────────┤              ├──────────────┤              ├──────────────┤
  │ Native HTTP  │              │ Lightweight, │              │ Extendable   │
  │ methods, auto│              │ low-memory,  │              │ via Strawberry│
  │ Swagger/OpenAPI             │ container-   │              │ or Ariadne & │
  │ docs out of  │              │ ready, async │              │ WebSockets   │
  │ the box.     │              │ non-blocking.│              │ support.     │
  └──────────────┘              └──────────────┘              └──────────────┘

```

* **REST API:** Fully compliant REST implementation out-of-the-box with automatic OpenAPI (`/docs`) and ReDoc (`/redoc`) dynamic documentation.
* **Microservices:** Low resource overhead, fast startup time, and native asynchronous support (`async`/`await`) make it the premier choice for distributed, containerized microservice architectures.
* **GraphQL & WebSockets:** Easily integrates with GraphQL libraries (e.g., Strawberry) and provides native support for real-time bidirectional WebSocket communication.

---

## 🏗️ System Architecture & Data Flow

This project demonstrates how client requests travel through FastAPI's modular router layer, pass through Pydantic schemas for data transformation, and interact with a JSON file storage layer.

```text
  [ Client Request ]
         │
         │ (HTTP GET / POST / PUT / PATCH / DELETE)
         ▼
  ┌──────────────┐      Includes Router      ┌──────────────┐
  │   main.py    │ ────────────────────────> │  router.py   │
  └──────────────┘                           └──────────────┘
                                                    │
                                                    │ Validates & Maps Fields
                                                    ▼
                                             ┌──────────────┐
                                             │  schema.py   │
                                             └──────────────┘
                                                    │
                                                    │ Reads / Writes
                                                    ▼
                                             ┌──────────────┐
                                             │  user.json   │
                                             └──────────────┘

```

---

## 📂 Project Structure

```text
.
├── main.py        # Application entry point, configuration, & router registration
├── router.py      # API endpoints, CRUD logic, and JSON persistence handling
├── schema.py      # Pydantic schemas, validation rules, and field aliases
└── user.json      # Flat-file database acting as local data storage

```

---

## 🛠️ Deep Dive: File Breakdown

### 1. `main.py` — *Application Entrypoint*

Initializes the FastAPI application instance, configures metadata for the automatic API documentation, and mounts the modular library router under the `/api/v1` prefix.

### 2. `router.py` — *API Controller & File I/O*

Contains all HTTP endpoint definitions:

* **`POST /records/`**: Creates a new record with check for duplicates.
* **`GET /records/`**: Fetches all records.
* **`GET /records/{name}`**: Retrieves a specific record by user name.
* **`PUT /records/{name}`**: Replaces an existing record entirely.
* **`PATCH /records/{name}`**: Performs a type-safe partial update using Pydantic's `exclude_unset=True`.
* **`DELETE /records/{name}`**: Removes a record from the JSON file.

### 3. `schema.py` — *Data Validation & Aliasing (The Engine)*

Leverages Pydantic v2 features:

* **Field Aliasing**: Bridges Pythonic snake_case variables (e.g., `book_name`) with spaced JSON keys (e.g., `"book name"`) using `validation_alias` and `serialization_alias`.
* **Request Lifecycle Segregation**: Distinct models for creation (`LibraryRecordCreate`), partial updates (`LibraryRecordUpdate`), and responses (`LibraryRecordResponse`).

```text
  Client JSON ("book name")  ──[validation_alias]──>  Python Schema (book_name)
  Python Schema (book_name)  ──[serialization_alias]─> Client JSON ("book name")

```

### 4. `user.json` — *Data Store*

Acts as a simple document database store for records:

```json
[
    {
        "name": "Ahmad",
        "book name": "Python for Beginners",
        "book author": "John Doe",
        "book price": 10000.0,
        "book status": "available"
    }
]

```

---

## 🔌 API Reference Table

Base URL: `[http://127.0.0.1:8000/api/v1](http://127.0.0.1:8000/api/v1)`

| Method | Endpoint | Description | Request Body | Response Model |
| --- | --- | --- | --- | --- |
| **GET** | `/` | System Health Check | *None* | `{"status": "online"}` |
| **GET** | `/api/v1/records/` | Get all library records | *None* | `List[LibraryRecordResponse]` |
| **POST** | `/api/v1/records/` | Create a new library record | `LibraryRecordCreate` | `LibraryRecordResponse` |
| **GET** | `/api/v1/records/{name}` | Get record by name | *None* | `LibraryRecordResponse` |
| **PUT** | `/api/v1/records/{name}` | Full replacement of a record | `LibraryRecordCreate` | `LibraryRecordResponse` |
| **PATCH** | `/api/v1/records/{name}` | Partial update of fields | `LibraryRecordUpdate` | `LibraryRecordResponse` |
| **DELETE** | `/api/v1/records/{name}` | Delete a record | *None* | `{"message": "..."}` |

---

## 🚀 Quickstart Guide

### 1. Prerequisites

Ensure Python 3.9+ is installed on your machine.

### 2. Installation

Clone the repository and install the required packages:

```bash
pip install fastapi uvicorn pydantic

```

### 3. Run the Server

Launch the application using `uvicorn`:

```bash
uvicorn main:app --reload

```

### 4. Explore Interactive API Docs

Once running, navigate to:

* **Interactive Swagger UI:** `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)`
* **Alternative ReDoc UI:** `[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)`

---

## 🎓 Concepts Mastered (Beginner to Pro)

```text
┌───────────────────────────────────────────────────────────────────────────┐
│                          DEVELOPMENT PROGRESSION                          │
├──────────────────────────────┬────────────────────────────────────────────┤
│ 🟢 Beginner                   │ • Async handler definitions (async def)    │
│                              │ • Basic HTTP methods & status codes        │
│                              │ • Reading & writing local JSON files       │
├──────────────────────────────┼────────────────────────────────────────────┤
│ 🟡 Intermediate              │ • Modular routing using APIRouter          │
│                              │ • Automatic validation with Pydantic       │
│                              │ • Structured Exception handling (404/400)  │
├──────────────────────────────┼────────────────────────────────────────────┤
│ 🔴 Pro                       │ • Pydantic field aliases for legacy keys   │
│                              │ • Partial updates using exclude_unset=True │
│                              │ • Dynamic OpenAPI custom error schemas     │
└──────────────────────────────┴────────────────────────────────────────────┘

```
