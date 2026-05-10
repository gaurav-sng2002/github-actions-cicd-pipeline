# GitHub Actions CI/CD Pipeline

End-to-end CI/CD example for a Dockerized FastAPI service. This repository demonstrates automated testing, Docker image build, and deployment simulation using GitHub Actions.

## Pipeline stages

```mermaid
flowchart LR
    A[Push or PR] --> B[Checkout]
    B --> C[Install Dependencies]
    C --> D[Run Tests]
    D --> E[Build Docker Image]
    E --> F[Security Placeholder]
    F --> G[Deployment Simulation]
```

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
uvicorn app.main:app --reload
```

## Docker

```bash
docker compose up --build
```

## Why this project matters

Recruiters and engineering teams can quickly see that the repository is not just code. It has testing, containerization, and automated workflow discipline.
