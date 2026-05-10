# GitHub Actions CI/CD Pipeline

[![CI/CD](https://github.com/gaurav-sng2002/github-actions-cicd-pipeline/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/gaurav-sng2002/github-actions-cicd-pipeline/actions)
![Python](https://img.shields.io/badge/python-3.11-blue?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?logo=docker&logoColor=white)
![Trivy](https://img.shields.io/badge/Trivy-security%20scan-orange?logo=aqua&logoColor=white)

A **real, runnable** end-to-end CI/CD pipeline for a Dockerized FastAPI service.  
Every push triggers: lint → test → Docker build → Trivy security scan → deployment simulation.

---

## Pipeline stages

```mermaid
flowchart LR
    A[git push / PR] --> B[Lint & Test\npytest · py_compile]
    B --> C[Docker Build\n+ Smoke Test]
    C --> D[Trivy Scan\nHIGH · CRITICAL CVEs]
    D --> E{main branch?}
    E -->|yes| F[Deploy Simulation\nrolling update]
    E -->|no| G[Done ✅]
```

---

## What's inside

| File | Purpose |
|------|---------|
| `.github/workflows/ci-cd.yml` | 4-stage pipeline with real Trivy integration |
| `.github/workflows/docker.yml` | Standalone Docker build check |
| `.github/workflows/security.yml` | Security-only scan on schedule |
| `app/main.py` | FastAPI with `/health`, `/echo/{msg}` endpoints |
| `Dockerfile` | Multi-stage-ready Python 3.11 slim image |
| `tests/test_main.py` | 4 pytest cases |

---

## Local setup

```bash
git clone https://github.com/gaurav-sng2002/github-actions-cicd-pipeline
cd github-actions-cicd-pipeline

python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Run app
uvicorn app.main:app --reload

# Run tests
pytest -v
```

### Docker

```bash
docker compose up --build
curl http://localhost:8000/health
```

---

## API endpoints

```bash
# Health — shows version, uptime, python version
curl http://localhost:8000/health

# Echo — used in pipeline smoke test
curl http://localhost:8000/echo/hello-world
```

**Sample health response:**
```json
{
  "status": "ok",
  "version": "1.0.0",
  "uptime_seconds": 3.14,
  "python_version": "3.11.9",
  "timestamp": "2025-05-10T15:00:00+00:00"
}
```

---

## CI/CD pipeline walkthrough

### Stage 1 — Lint & Test
- `py_compile` catches syntax errors immediately
- `pytest -v` runs all tests with short traceback on failure

### Stage 2 — Docker Build & Smoke Test
- Builds the image tagged with `github.sha`
- Runs the container and hits `/health` and `/echo/hello-world` with `curl --fail`
- Fails the job if either endpoint returns a non-2xx

### Stage 3 — Trivy Security Scan
- Scans the Docker image for `HIGH` and `CRITICAL` CVEs
- Uses `aquasecurity/trivy-action@0.20.0`
- Set `exit-code: "1"` to make CVEs fail the pipeline in production

### Stage 4 — Deploy Simulation
- Runs only on pushes to `main`
- Shows exactly where to plug in `aws ecs update-service`, `kubectl set image`, or `vercel deploy --prod`

---

## Adapt for your own project

```yaml
# Replace the deploy step in ci-cd.yml with one of:

# AWS ECS
- run: aws ecs update-service --cluster prod --service my-api --force-new-deployment

# Kubernetes
- run: kubectl set image deployment/my-api api=$IMAGE_NAME:${{ github.sha }}

# Vercel
- run: vercel deploy --prod --token ${{ secrets.VERCEL_TOKEN }}
```
