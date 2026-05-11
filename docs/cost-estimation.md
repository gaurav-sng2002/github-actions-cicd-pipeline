# Cost Estimation for CI/CD Pipeline

GitHub Actions provides 2,000 free minutes per month for free accounts. For enterprise or public repositories, minutes are free.

## Estimated Minutes per Run
- **Continuous Integration (CI):** ~5 mins × $0.008/min = $0.04
- **Security Scanning:** ~8 mins × $0.008/min = $0.06
- **Release & Docker Build:** ~15 mins × $0.008/min = $0.12

## Monthly Estimate
Assuming 10 PRs per week (40/month) + 4 releases per month:
- CI: 40 × 5m = 200 mins
- Security: 40 × 8m = 320 mins
- Release: 4 × 15m = 60 mins
- **Total:** 580 minutes / month (Well within the 2,000 free tier!)

## Tips to Minimize Costs
1. **Caching:** Dependency caching (npm/pip) saves ~1-2 mins per run.
2. **Path Filters:** Configure workflows to only run when specific paths change (`paths: ['src/**']`).
3. **Concurrency:** `cancel-in-progress` automatically cancels redundant queued builds.
