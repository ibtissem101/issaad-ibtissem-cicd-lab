# Flask + Redis CI/CD Lab (TP7)

Flask application with a Redis-backed visit counter, automated with Pytest
and delivered through a GitHub Actions pipeline that builds and publishes a
Docker image to the GitHub Container Registry (GHCR).

## Stack

- Python 3.11 / Flask 3.0.3
- Redis 7 (visit counter)
- Pytest 8.3.2 (automated tests)
- Docker / Docker Compose
- GitHub Actions → `ghcr.io/issaad-ibtissem/issaad-ibtissem-cicd-lab`

## Run locally with Docker Compose

```bash
docker compose -p issaad-ibtissem up --build -d
# http://localhost:5000
docker compose -p issaad-ibtissem down
```

## Run the tests

```bash
python -m pytest -v
```

## CI/CD pipeline

`.github/workflows/ci-cd.yml` runs on every push / pull request to `main`:

1. **test** — checks out the code, installs dependencies, runs Pytest.
2. **build-and-publish** — only on a push to `main`, only if `test` succeeded:
   logs in to GHCR, builds the image and pushes two tags (`latest` and the
   commit SHA).
