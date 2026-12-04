# Cloud Infrastructure Support Automation

A beginner-friendly local Docker portfolio lab for infrastructure monitoring and automated incident handling.

## Current milestone
**Phase 1 — workstation setup and project scaffold.** The initial Compose stack runs Prometheus and Grafana. Windows host metrics, alerting, Alertmanager, the Python webhook adapter and Zammad are added in later phases.

## Target architecture
```mermaid
flowchart TD
    W[Windows 11 host] --> E[Windows Exporter]
    E --> P[Prometheus]
    P --> G[Grafana]
    P --> R[Prometheus alert rules]
    R --> A[Alertmanager]
    A --> I[Python webhook adapter]
    I --> Z[Zammad]
    Z --> H[Administrator investigates and resolves]
    H --> V[Verify recovery]
    V --> P
```

The Python adapter translates Alertmanager's webhook payload into the ticket request format expected by Zammad.

## Prerequisites
- Windows 11
- WSL 2 with Ubuntu
- Docker Desktop using the WSL 2 backend
- Git for Windows
- 16 GB RAM is a good starting point for this staged lab

## Start Phase 1 services
From PowerShell, in this directory:
```powershell
Copy-Item .env.example .env
notepad .env
docker compose config
docker compose up -d
docker compose ps
```
Set a strong local Grafana password in `.env` before starting.

Open:
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

Grafana username: `admin`. Password: the value configured in `.env`.

Stop services without deleting data:
```powershell
docker compose down
```
Remove persistent lab data (destructive):
```powershell
docker compose down -v
```

## Project structure
```text
.
├── README.md
├── docker-compose.yml
├── .env.example
├── .gitignore
├── prometheus/prometheus.yml
├── grafana/provisioning/datasources/prometheus.yml
└── docs/
    ├── architecture.md
    └── incident-workflow.md
```

## Security
- Never commit `.env`, API tokens, passwords or private keys.
- Commit `.env.example` only; it contains a placeholder.
- Services bind to `127.0.0.1` and are local to this machine by default.
- This is a learning lab, not a production deployment.

## Roadmap
1. Workstation setup and starter Compose stack.
2. Install Windows Exporter and collect Windows host metrics.
3. Build Grafana dashboards.
4. Add Prometheus alert rules and Alertmanager.
5. Build the Python webhook adapter and integrate Zammad.
6. Run controlled incident simulations and document recovery.
7. Publish the repository and a technical article.
