# Rollback Runbook

1. Capture logs: `docker compose logs --tail=100`.
2. Stop the current release: `docker compose down`.
3. Checkout the last known good tag or commit.
4. Rebuild and start services.
5. Validate health, metrics, and frontend route.
6. Document root cause and prevention steps.
