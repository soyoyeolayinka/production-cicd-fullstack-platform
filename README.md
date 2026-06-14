# Production CI/CD Fullstack Platform

A production-style DevOps portfolio project showing how I package, validate, deploy, and monitor a fullstack application. The stack uses a Flask API, static frontend served by Nginx, PostgreSQL, Redis, Docker Compose, GitHub Actions, Prometheus, and Grafana.

## What this demonstrates

- Containerized frontend, backend, database, cache, monitoring, and reverse proxy services.
- CI pipeline with lint/test/build stages and Docker image validation.
- Production-style environment separation through `.env.example` and compose profiles.
- Prometheus metrics exposed by the API and scraped into a monitoring stack.
- Practical runbooks for deployment checks, rollback, and incident response.

## Architecture

```mermaid
flowchart LR
  User[User] --> Nginx[Nginx reverse proxy]
  Nginx --> Frontend[Static frontend]
  Nginx --> API[Flask API]
  API --> Postgres[(PostgreSQL)]
  API --> Redis[(Redis)]
  Prometheus --> API
  Grafana --> Prometheus
```

## Quick start

```bash
cp .env.example .env
docker compose up --build
```

Open:

- Frontend: http://localhost:8080
- API health: http://localhost:5000/health
- Metrics: http://localhost:5000/metrics
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Recruiter note

This project is intentionally small, but the delivery practices are the point: repeatable builds, health checks, observability, deployment documentation, and rollback thinking.
