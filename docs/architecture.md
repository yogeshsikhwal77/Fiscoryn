# Fiscoryn — System Architecture

## Architecture Overview

Fiscoryn follows a modular monolith architecture.

## Core Modules

### Frontend

Next.js application responsible for user interaction,
financial dashboards and data visualization.

### Backend

FastAPI application responsible for REST APIs,
authentication, authorization, database access
and application orchestration.

### Intelligence

Independent Python modules responsible for:

- Deterministic financial computation
- Cash flow forecasting
- Transaction classification
- Anomaly detection
- Agentic AI
- Financial document RAG
- Scenario simulation

### Database

PostgreSQL with pgvector for relational financial
data and document embeddings.

## Dependency Rules

- Frontend communicates with the backend through REST APIs.
- Backend accesses the database and intelligence modules.
- Intelligence must never import backend/app.
- Financial computations must remain deterministic.
- Agent tools must be read-only and tenant-scoped.

## Development Status

Initial architecture defined.
Detailed architecture and data flow will be developed
during Day 1 and subsequent implementation.


## Backend Architecture — Day 1

### Application Entry Point

- `backend/app/main.py` initializes FastAPI.
- `backend/app/api/v1/router.py` manages versioned API routes.
- Pydantic validates incoming request bodies and response data.
- Uvicorn runs the ASGI application.

### Request Lifecycle

Client → Uvicorn → FastAPI Routing → Validation →
Endpoint Handler → Serialization → JSON Response

### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Application liveness check |
| POST | /api/v1/sample | Validate sample financial data |
| GET | /docs | Interactive API documentation |
| GET | /redoc | API reference |
| GET | /openapi.json | OpenAPI specification |

### Architecture Boundaries

- Frontend communicates with the backend through REST APIs.
- Backend manages database access, security and orchestration.
- Intelligence modules receive data or scoped dependencies.
- Intelligence must never import from backend/app.
- Financial calculations use Decimal and deterministic functions.

### Python Execution Convention

Execute Python commands from the repository root.
Use backend.app imports consistently.

### Current Limitations

The health endpoint verifies application liveness only.
The sample endpoint validates data without persisting it.
Database connectivity and authentication are not implemented yet.
