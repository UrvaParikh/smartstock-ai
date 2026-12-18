# SmartStock AI

An AI-ready inventory management platform built with React, TypeScript, FastAPI and PostgreSQL.

> Portfolio project: this repository provides a runnable foundation for an inventory MVP. AI assistant, forecasting, authentication and production deployment are planned modules, not yet implemented.

## Features in this starter
- Product catalogue API with create/list operations
- PostgreSQL persistence through SQLAlchemy
- React + TypeScript dashboard starter
- Docker Compose development environment
- Pytest API tests
- GitHub Actions backend CI
- Environment-based configuration

## Architecture
```text
smartstock-ai/
├── backend/       FastAPI application, models, schemas, routes and tests
├── frontend/      React + TypeScript application
├── infra/         Docker Compose
└── .github/       CI workflow
```

## Quick start (Docker)
1. Copy `.env.example` to `.env`.
2. Run `docker compose -f infra/docker-compose.yml up --build`.
3. API docs: http://localhost:8000/docs
4. Frontend: http://localhost:5173

## Local backend
```bash
cd backend
python -m venv .venv
# Activate the virtual environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```
The backend defaults to SQLite for local quick-start if `DATABASE_URL` is not set.

## Local frontend
```bash
cd frontend
npm install
npm run dev
```

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/api/v1/products` | List products |
| POST | `/api/v1/products` | Create a product |

## Roadmap
- [ ] Authentication and role-based access control
- [ ] Supplier and purchase-order management
- [ ] Stock movements and audit history
- [ ] Sales and low-stock alerts
- [ ] Dashboard analytics
- [ ] AI assistant with grounded inventory queries
- [ ] Demand forecasting with evaluation metrics
- [ ] Frontend integration tests and end-to-end tests
- [ ] Production deployment and observability

## Engineering standards
- Keep secrets in environment variables; never commit `.env`.
- Validate inputs at the API boundary.
- Add tests for every business rule.
- Use migrations (Alembic) before production database changes.
- Document AI limitations and evaluate model outputs before relying on them.

## License
MIT — see `LICENSE`.
