# FastAPI Backend Development

A hands-on collection of Python projects documenting my journey into backend engineering with **FastAPI**. This repository moves from the fundamentals of building HTTP APIs to request validation, custom error handling, database-backed CRUD operations, and API design.

The focus is on understanding how backend systems are structured and how individual concepts come together in working projects—not just collecting code snippets.

> **Repository:** [singhnilay/fast-api-tutorials](https://github.com/singhnilay/fast-api-tutorials)

## About me

I'm **Nilay Pratap Singh**, a Computer Science Engineering student at **BML Munjal University**, interested in backend engineering, software development, and building practical products.

I enjoy breaking down technical problems, learning by implementing, and turning concepts into working systems. This repository is part of that process: each project introduces backend concepts through a small, understandable API.

- **Primary language:** Python
- **Backend framework:** FastAPI
- **Data validation:** Pydantic
- **Database and ORM:** SQLite and SQLModel
- **API documentation:** OpenAPI, Swagger UI, and ReDoc

## What this repository demonstrates

| Area | What I have worked with |
| --- | --- |
| API development | Defining routes, HTTP methods, path and query parameters |
| Request handling | Working with request objects and JSON request bodies |
| Data validation | Pydantic models and field validators |
| API contracts | Response models and structured JSON responses |
| Error handling | HTTP exceptions, custom exception classes, and exception handlers |
| Database integration | SQLModel, SQLite, sessions, and table creation |
| CRUD workflows | Creating, reading, updating, and deleting records |
| Querying | Filtering, pagination, and aggregation |
| Application lifecycle | FastAPI lifespan events and startup initialization |
| API discoverability | Automatically generated OpenAPI documentation |

## Projects

### 1. FastAPI foundations — `getting-started/`

A starting point for understanding how a FastAPI application is created and how it handles HTTP requests.

**Explores:**
- Creating a FastAPI application and configuring its metadata.
- Defining GET endpoints and returning JSON.
- Using path and query parameters.
- Inspecting request methods, URLs, headers, and query parameters.
- Organising endpoint descriptions and tags.
- Exploring generated API documentation.

### 2. ChaiPoint Menu API — `project-1/`

A read-oriented menu API for a fictional café. It exposes menu data to clients such as kiosk displays and mobile applications.

**Features:**
- Retrieve the complete menu.
- Filter menu items by category.
- Retrieve an individual item by its ID.
- Validate response structures with Pydantic models.
- Return meaningful HTTP 404 errors when a category or item is not found.

**Endpoints:**

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | API welcome message |
| GET | `/menu` | Retrieve menu items |
| GET | `/menu?category=chai` | Filter by category |
| GET | `/menu/{item_id}` | Retrieve an item by ID |

### 3. Indian PIN Code Lookup API — `project-2/`

An API that looks up location information using Indian six-digit PIN codes. It also introduces bulk lookup and deliberate error-response design.

**Features:**
- Look up a PIN code and return its city, state, and district.
- Validate PIN-code format.
- Look up multiple PIN codes in one request.
- Limit bulk requests to 20 PIN codes.
- Handle invalid formats and missing PIN codes using custom exceptions and exception handlers.
- Use Pydantic models to validate incoming request bodies.

**Endpoints:**

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/` | API health message |
| GET | `/pincode/{code}` | Look up one PIN code |
| POST | `/pincode/bulk` | Look up multiple PIN codes |

### 4. RangManch Review API — `project-3/`

A database-backed review API designed around a theatre platform's audience-feedback workflow. This project brings together FastAPI, SQLModel, and SQLite.

**Features:**
- Create a review for a play.
- Prevent duplicate reviews by the same reviewer for the same play.
- List reviews with optional play-name filtering and pagination.
- Retrieve a review by ID.
- Update a review using partial updates.
- Delete a review.
- Calculate the average rating and review count for a play.
- Create database tables during application startup using FastAPI lifespan events.
- Manage database access through SQLModel sessions and dependency injection.

**Endpoints:**

| Method | Endpoint | Purpose |
| --- | --- | --- |
| POST | `/reviews/create` | Create a review |
| POST | `/reviews/list` | List reviews with optional filters and pagination |
| GET | `/reviews/average/{playName}` | Get average rating and review count |
| GET | `/reviews/review/{id}` | Retrieve a review |
| PATCH | `/reviews/update/{id}` | Partially update a review |
| DELETE | `/reviews/delete/{id}` | Delete a review |

See [the client requirements and technical overview](project-3/CLIENT_REVIEW.md) for additional context.

## Repository structure

```text
fast-api-tutorials/
├── getting-started/
│   ├── 01-fastapi-foundation.py
│   ├── main.py
│   └── requirements.txt
├── project-1/
│   ├── data.py
│   ├── main.py
│   ├── models.py
│   └── requirements.txt
├── project-2/
│   ├── client-brief.txt
│   ├── data.py
│   ├── exceptions.py
│   ├── main.py
│   ├── models.py
│   └── requirements.txt
└── project-3/
    ├── CLIENT_REVIEW.md
    ├── database.py
    ├── main.py
    ├── models.py
    ├── requirements.txt
    └── routes/
        └── reviews.py
```

## Run a project locally

Each project has its own `requirements.txt`. Run commands from the relevant project directory.

**1. Clone the repository**

```bash
git clone https://github.com/singhnilay/fast-api-tutorials.git
cd fast-api-tutorials
```

**2. Create and activate a virtual environment**

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

For example, to run Project 3:

```bash
cd project-3
pip install -r requirements.txt
```

**4. Start the API**

```bash
uvicorn main:app --reload
```

For the other projects, return to the repository root and repeat the install and run steps inside the corresponding directory.

**5. Explore the API**

Once the server is running, open:

- Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## How I approach development

I learn by building, testing, debugging, and improving small systems. My approach is to understand the requirement first, define clear request and response contracts, validate inputs, handle failure cases deliberately, and keep application logic organised.

This repository is a learning portfolio and is evolving as I take on more complex backend work. The projects are educational implementations; they should not be interpreted as production-deployed services.

## Let's connect

I'm open to **backend development internships, software engineering opportunities, and opportunities to collaborate on practical projects**.

- **GitHub:** [@singhnilay](https://github.com/singhnilay)
- **LinkedIn:** [Connect with me](https://www.linkedin.com/in/nilay-pratap-singh/)

Feel free to explore the projects or reach out to discuss an opportunity.

---

*Built with Python, curiosity, and a lot of debugging.*
