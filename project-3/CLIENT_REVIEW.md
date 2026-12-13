# Rang Manch Review API - Client Requirements & Tutorial Overview

## Project Context
**Client:** Rang Manch - Pune-based theatre booking startup  
**Domain:** Mini-theatre booking platform (non-Mumbai markets)  
**Component:** Review/Rating API for audience feedback on theatre shows

## Core Requirements

### Functional Requirements
- **Create Review**: POST `/review` - Audience can rate and review theatres
- **List Reviews**: GET `/review` - Paginated list of all reviews (skip/limit)
- **Update Review**: PATCH `/review/{review_id}` - Modify existing review
- **Delete Review**: DELETE `/review/{review_id}` - Remove review by ID
- **Average Rating**: Aggregation query for average rating per play/theatre

### Technical Requirements
- **Full CRUD API** backed by SQLite database
- **SQLModel ORM** (SQLAlchemy + Pydantic integration)
- **FastAPI Lifespan** events for startup/shutdown logic
- **Session Dependency Injection** for database sessions
- **Pagination Support** using skip/limit parameters
- **Aggregation Queries** for average rating calculations

## System Architecture Diagram

```
┌─────────────────┐     HTTP Requests      ┌──────────────────┐
│  Client App     │ ─────────────────────► │  FastAPI Server  │
│  (Theatre App)  │ ◄───────────────────── │  (Review API)    │
└─────────────────┘                        └────────┬─────────┘
                                                    │
                                                    ▼
                                           ┌──────────────────┐
                                           │  SQLModel Session │
                                           │  (ORM Layer)      │
                                           └────────┬─────────┘
                                                    │
                                                    ▼
                                           ┌──────────────────┐
                                           │  SQLite Database │
                                           │  (Swappable:     │
                                           │   Postgres,      │
                                           │   MySQL, etc.)   │
                                           └──────────────────┘
```

### API Endpoints Flow
- **POST `/review`** → Create review → SQLModel Session → SQLite
- **GET `/review`** → List reviews (paginated) → SQLModel Session → SQLite
- **PATCH `/review/{id}`** → Update review → SQLModel Session → SQLite
- **DELETE `/review/{id}`** → Delete review → SQLModel Session → SQLite
- **GET Average Rating** → Aggregation query → SQLModel Session → SQLite

## Key Learning Takeaways

### 1. SQLModel ORM
- Combines SQLAlchemy (database toolkit) with Pydantic (data validation)
- Single model definition for both database schema and API validation
- Native FastAPI integration with automatic OpenAPI docs

### 2. SQLite as Zero-Config Database
- File-based, no server process required
- Supports full SQL querying capabilities
- Production-ready (used by Turso, etc. at scale)
- Easy swap to Postgres/MySQL via connection string change

### 3. FastAPI Lifespan Events
- Startup logic: Database initialization, connection pooling
- Shutdown logic: Clean connection cleanup
- Replaces deprecated `on_event("startup")`/`on_event("shutdown")`

### 4. Session Dependency Injection
- `Depends(get_session)` pattern for database sessions
- Automatic session lifecycle management (commit/rollback/close)
- Thread-safe, request-scoped sessions

### 5. Full CRUD Operations
- Create: `session.add()`, `session.commit()`, `session.refresh()`
- Read: `session.exec(select(Review)).all()` with pagination
- Update: Fetch → modify → `session.commit()`
- Delete: Fetch → `session.delete()` → `session.commit()`

### 6. Pagination (Skip/Limit)
- `skip` (offset) and `limit` parameters
- Standard pattern: `SELECT * FROM reviews OFFSET skip LIMIT limit`
- Efficient for large datasets

### 7. Aggregation Queries
- SQL `AVG(rating)` for average rating per play
- SQLModel `func.avg()` with `group_by()`
- Efficient single-query calculation vs. application-level computation

## Development Setup
```bash
python3 -m venv venv
source venv/bin/activate
# Select venv interpreter in IDE
```

## Tech Stack
- **Framework**: FastAPI
- **ORM**: SQLModel (SQLAlchemy + Pydantic)
- **Database**: SQLite (development), swappable to Postgres/MySQL
- **Validation**: Pydantic (built into SQLModel)
- **API Docs**: Auto-generated Swagger UI / ReDoc