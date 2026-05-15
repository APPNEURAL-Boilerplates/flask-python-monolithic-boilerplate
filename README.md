# Flask Python Monolithic Boilerplate

Production-minded Flask monolithic boilerplate with structured layers.

## Features

- Flask 3 with Pydantic validation
- Layered architecture (API, Service, Repository)
- Structured error handling
- Health & readiness endpoints
- In-memory CRUD example (items)
- Pytest with coverage
- Docker & docker-compose

## Getting Started

```bash
make install
make dev
```

## Scripts

| Script | Description |
|--------|-------------|
| `make dev` | Run development server |
| `make test` | Run tests |
| `make check` | Lint + type check + test |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Service info |
| GET | `/api/v1/health` | Health check |
| GET | `/api/v1/ready` | Readiness check |
| GET | `/api/v1/items` | List items |
| POST | `/api/v1/items` | Create item |
| GET | `/api/v1/items/<id>` | Get item |
