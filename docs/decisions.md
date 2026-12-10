# Fiscoryn — Architecture Decision Log

## ADR-001: Python Version

- Date: 2026-12-08
- Status: Accepted
- Decision: Use Python 3.11.
- Reason: Broad compatibility with backend, ML and AI libraries.
- Alternative: Python 3.14.
- Trade-off: Newer Python language features are unavailable.

## ADR-002: Virtual Environment

- Date: 2026-12-08
- Status: Accepted
- Decision: Maintain the virtual environment in backend/.venv.
- Reason: Centralized Python dependency management for backend,
  intelligence, evaluation and testing.
- Alternative: Separate environments for each module.
- Trade-off: All Python modules share dependency versions.

## ADR-003: Modular Monolith

- Date: 2026-12-08
- Status: Accepted
- Decision: Separate frontend, backend and intelligence modules.
- Reason: Clear responsibilities with lower deployment complexity.
- Alternative: Microservices.
- Trade-off: Less independent service scalability.

## ADR-004: Progressive Dependency Installation

- Date: 2026-12-08
- Status: Accepted
- Decision: Install dependencies when their modules are developed.
- Reason: Avoid unnecessary dependencies and simplify debugging.
- Trade-off: Requirements must be updated throughout development.

## ADR-005: Dependency Reproducibility

- Date: 2026-12-08
- Status: Accepted
- Decision: Maintain direct dependencies in requirements.txt
  and resolved versions in requirements-lock.txt.
- Reason: Reproducible environments and clear dependency ownership.
- Trade-off: Both files require maintenance.


## ADR-006: API Versioning and Routing

- Date: 2026-12-11
- Status: Accepted
- Decision: Use FastAPI APIRouter with the /api/v1 prefix.
- Reason: Maintain modular routing and versioned API contracts.
- Alternative: Register every endpoint directly in main.py.
- Trade-off: Additional router registration is required.
- Exception: Application-level health checks remain unversioned.

## ADR-007: Python Import Convention

- Date: 2026-12-11
- Status: Accepted
- Decision: Execute Python commands from the repository root
  using backend.app and intelligence imports.
- Reason: Maintain consistent imports across project modules.
- Alternative: Execute the backend from its own directory.
- Trade-off: Startup commands must follow the root-based convention.
