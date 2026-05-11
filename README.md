# Production CI/CD Template

**Production CI/CD in one click. Docker builds, security scanning, multi-cloud deployment, Slack alerts. Just add your repo.**

## The Problem
Teams spend weeks building reliable CI/CD pipelines from scratch. You string together random YAML snippets, fight with caching logic, struggle to get multi-arch Docker builds working, and realize security scanning was left out entirely. 

## The Solution
This template gives you a 5-star, production-ready DevOps infrastructure in one click.

[![Use this template](https://img.shields.io/badge/Use_this_template-green?style=for-the-badge&logo=github)](https://github.com/new?template_name=github-actions-cicd-pipeline&template_owner=YOUR_ORG)

### Architecture
1. **Push to PR:** PR Validation, Security Scanning (SAST, SCA), Unit/Integration Tests.
2. **Merge to Main:** Build multi-arch Docker Image, Publish to GHCR.
3. **Release Tag:** Generate Changelog, GitHub Release.
4. **Deploy:** Multi-cloud deployment targets via dispatch or release trigger.

## Quick Start
1. Click **Use this template**.
2. Clone your new repository.
3. Run `./setup.sh` to configure it for your stack (Python/Node, AWS/GCP/Azure).
4. Push your code. The CI runs automatically!

## Workflows Overview

| Workflow | Trigger | Purpose |
|----------|---------|---------|
| `ci.yml` | Push, PR | Matrix testing, linting, type checks, coverage caching. |
| `security.yml` | Push, PR, Cron | Dependency audit, CodeQL, TruffleHog secrets, Trivy container scan. |
| `release.yml` | Tag (`v*`) | Docker multi-arch build, GHCR push, semantic release changelog. |
| `deploy.yml` | Dispatch, Release | Environment-based multi-cloud deployments with rollbacks. |
| `pr-validation.yml`| PR | Conventional commits, description checks, size labeling. |

## Deployment Targets
Supported targets include AWS ECS/Fargate, Google Cloud Run, Azure Container Apps, Vercel, Fly.io, and standard Kubernetes via Helm/Kustomize. See `docs/deployment-targets.md`.

## Secrets Checklist
To enable full functionality, set these in `Settings -> Secrets & Variables -> Actions`:
- `CODECOV_TOKEN`: For test coverage
- `SLACK_WEBHOOK_URL`: For notifications
- Cloud provider credentials (`AWS_ACCESS_KEY_ID`, etc.)

## Customization
Read `docs/customizing.md` or edit `.github/template-config.json` after running setup.

## Ecosystem & Roadmap
- [x] Matrix testing & Caching
- [x] Security suite
- [x] Multi-cloud actions
- [ ] Infrastructure as Code integration (Terraform)

## License
MIT
