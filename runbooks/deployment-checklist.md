# Deployment Checklist

1. Confirm the target branch is protected and CI is green.
2. Confirm `.env` values exist for the target environment.
3. Run `docker compose config` to validate the compose file.
4. Run `docker compose up --build -d`.
5. Check `docker compose ps` and `docker compose logs api --tail=50`.
6. Verify `/health`, `/api/releases`, and `/metrics`.
7. Confirm Prometheus target is up and Grafana receives data.
8. Record release version, commit hash, and validation result.
