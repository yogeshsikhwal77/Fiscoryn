# Fiscoryn

> From Financial Data to Intelligent Decisions.

Fiscoryn is an end-to-end AI-powered financial intelligence system combining deterministic financial computation, predictive machine learning, Agentic AI and financial document intelligence.

## Development Status

Currently under development.

## Technology Stack

- Frontend: Next.js, TypeScript, Tailwind CSS, Recharts
- Backend: FastAPI, SQLAlchemy, Alembic
- Database: PostgreSQL, pgvector
- Machine Learning: Scikit-learn, XGBoost
- Agentic AI: LangGraph
- Infrastructure: Docker, GitHub Actions

## Development Setup

Requires Python 3.11, Node.js, Git and Docker.

```powershell
py -3.11 -m venv backend\.venv
.\backend\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements-lock.txt
```

## Documentation

- [Development Progress](docs/progress.md)
- [Architecture Decisions](docs/decisions.md)
- [System Architecture](docs/architecture.md)

## Evaluation

FiscBench — a reproducible evaluation framework for financial calculations, machine learning models and agentic workflows.

Detailed documentation and evaluation results will be added as development progresses.