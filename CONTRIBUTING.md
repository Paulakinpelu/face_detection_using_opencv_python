# Contributing

## Production-ready standards

- GitHub is the single source of truth; save Colab changes back with **File → Save a copy in GitHub**.
- No secrets, credentials or personal data in commits.
- Headless operation must remain supported; do not require a display in CI.
- Update README/docs and APA 7th reference when outputs change.

## Local checks

```bash
pip install ruff pytest
ruff check tests
ruff format --check tests
pytest -q
```

## CI/CD

Quality and existing CI run on push and pull requests. Merge only when all checks pass; deployment/release follows a green main branch.
