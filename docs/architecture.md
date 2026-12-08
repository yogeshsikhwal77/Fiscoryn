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