# FastAPI Issue Tracker

## Overview

This project is a simple **Issue Tracker REST API** built using **FastAPI**. It demonstrates how to build a RESTful API with CRUD operations, request validation, middleware, and modular project organization.

---

# What is FastAPI?

FastAPI is a modern, high-performance web framework for building APIs with Python.

It is built on top of:

* **Starlette** – lightweight ASGI web framework
* **Pydantic** – data validation and serialization

### Features

* Fast performance
* Automatic request validation
* Automatic Swagger documentation
* Automatic OpenAPI generation
* Async support
* Type hints

---

# Project Setup

## 1. Create a Virtual Environment

```bash
python3 -m venv .venv
```

---

## 2. Activate the Virtual Environment

Linux / macOS

```bash
source .venv/bin/activate
```

Windows

```bash
.venv\Scripts\activate
```

---

## 3. Install FastAPI

```bash
pip install "fastapi[standard]"
```

The `standard` package installs:

* FastAPI
* Uvicorn (ASGI server)
* python-multipart
* email-validator
* Other recommended dependencies

---

## 4. Create the Entry Point

```
main.py
```

This file creates the FastAPI application and registers routes and middleware.

---

## 5. Run the Server

```bash
fastapi dev main.py
```

or

```bash
uvicorn main:app --reload
```

The server runs at

```
http://127.0.0.1:8000
```

---

# Interactive API Documentation

FastAPI automatically generates API documentation.

Swagger UI

```
http://127.0.0.1:8000/docs
```

Alternative Documentation

```
http://127.0.0.1:8000/redoc
```

---

# Project Structure

```
.
├── app
│   ├── middleware
│   │   └── timer.py
│   │
│   ├── routes
│   │   └── issues.py
│   │
│   ├── schemas.py
│   └── storage.py
│
├── data
│   └── issues.json
│
├── Documentation
│
├── main.py
│
└── requirements.txt
```

---

# Folder Explanation

## main.py

Application entry point.

Responsibilities:

* Create FastAPI application
* Register routers
* Register middleware
* Configure CORS

---

## app/routes/issues.py

Contains all Issue API endpoints.

Example:

* GET all issues
* GET issue by ID
* POST new issue
* PUT update issue
* DELETE issue

Instead of

```python
@router.get("/issues")
```

we create a router with a prefix:

```python
router = APIRouter(
    prefix="/api/v1/issues",
    tags=["issues"]
)
```

Benefits:

* Cleaner code
* API versioning
* Better Swagger grouping

---

## app/storage.py

Handles reading and writing JSON data.

Responsibilities:

* Load issues
* Save issues

Since this project doesn't use a database, data is stored in:

```
data/issues.json
```

---

## app/schemas.py

Defines request and response models using Pydantic.

Schemas validate incoming requests before they reach the route.

Examples:

* IssueCreate
* IssueUpdate
* IssueOut

Also defines Enums:

* IssueStatus
* IssuePriority

These restrict values to valid options.

---

## UUID

Every new issue gets a unique ID.

```python
uuid.uuid4()
```

Example:

```
3ec8b438-d50d-4c4b-a410-94eb8b019f67
```

---

# Middleware

Location:

```
app/middleware/timer.py
```

Middleware executes before and after every request.

In this project it:

* Records request start time
* Calculates execution time
* Adds a custom response header

Example:

```
X-Process-Time: 0.0042 seconds
```

---

# Async Functions

FastAPI supports asynchronous functions.

Example:

```python
async def get_issue():
    ...
```

Async functions improve performance when handling I/O operations such as:

* Database queries
* API calls
* File operations

---

# CORS

Configured inside:

```
main.py
```

```python
from fastapi.middleware.cors import CORSMiddleware
```

Purpose:

Allows frontend applications from different origins to access the API.

Example:

React

```
http://localhost:5173
```

calling

```
http://localhost:8000
```

Without CORS, browsers block these requests.

---

# Dependency Management

Generate a list of installed packages.

```bash
pip freeze > requirements.txt
```

Install dependencies later using:

```bash
pip install -r requirements.txt
```

This works similarly to `package.json` in Node.js, although `requirements.txt` only lists package versions and does not include project metadata.

---

# Technologies Used

* Python 3.12
* FastAPI
* Starlette
* Uvicorn
* Pydantic
* JSON Storage

---

# API Endpoints

| Method | Endpoint            | Description     |
| ------ | ------------------- | --------------- |
| GET    | /api/v1/issues      | Get all issues  |
| GET    | /api/v1/issues/{id} | Get issue by ID |
| POST   | /api/v1/issues      | Create issue    |
| PUT    | /api/v1/issues/{id} | Update issue    |
| DELETE | /api/v1/issues/{id} | Delete issue    |

---

# Project Workflow

```
Client
   │
   ▼
FastAPI
   │
   ▼
Router
   │
   ▼
Schema Validation
   │
   ▼
Storage Layer
   │
   ▼
issues.json
   │
   ▼
Response
```
