# Cloud Infrastructure Support Automation

A local Docker-based infrastructure monitoring and support automation lab built to demonstrate container monitoring, alert detection, automated incident ticket creation, and recovery verification.

This project demonstrates how infrastructure monitoring tools can work together to identify operational issues and automatically create support tickets for administrator investigation.

## Project Article

I documented the development of this project in a Medium article, covering the architecture, implementation, testing, troubleshooting, and lessons learned.

Read the full article:
https://medium.com/@moritzknight/building-a-cloud-support-automation-lab-with-docker-prometheus-grafana-and-zammad-836a33eb63af

## Project Overview

The lab uses Prometheus and cAdvisor to monitor Docker containers, Grafana to visualize metrics, Alertmanager to route alerts, and a Python FastAPI adapter to integrate monitoring events with Zammad.

The project runs locally on Windows 11 using Docker Desktop and the WSL 2 backend.

## Architecture

```mermaid
flowchart TD
    C[Docker Containers] --> CA[cAdvisor]
    CA --> P[Prometheus]
    P --> G[Grafana Dashboard]
    P --> R[Prometheus Alert Rules]
    R --> A[Alertmanager]
    A --> F[FastAPI Webhook Adapter]
    F --> Z[Zammad Ticketing System]
    Z --> H[Administrator Investigates]
    H --> V[Verify Recovery]
    V --> P
```

### Technology Stack

| Technology | Purpose |
|---|---|
| Docker Desktop | Container environment |
| cAdvisor | Container resource metrics |
| Prometheus | Metrics collection and alert evaluation |
| Grafana | Monitoring dashboards and visualization |
| Alertmanager | Alert routing and notification |
| Python / FastAPI | Webhook integration |
| HTTPX | HTTP communication with Zammad |
| Zammad | Support ticket management |
| PowerShell | Windows administration and testing |
| Git / GitHub | Version control and project publication |

## Implemented Features

- Docker container monitoring using cAdvisor.
- Prometheus metrics collection and querying.
- Grafana dashboard for container CPU and memory usage.
- Prometheus alert rules for high CPU and memory consumption.
- Critical alert rule for cAdvisor exporter availability.
- Alertmanager webhook integration.
- Python FastAPI adapter for processing monitoring alerts.
- Automated Zammad ticket creation.
- Controlled incident simulations and recovery verification.

## Project Screenshots

### Grafana Monitoring Dashboard

![Grafana dashboard showing container CPU and memory usage](screenshots/grafana-monitoring-dashboard.png)

### Prometheus Alert Rules

![Prometheus alert rules for CPU, memory and cAdvisor availability](screenshots/prometheus-alert-rules.png)

### Zammad Incident Tickets

![Zammad tickets generated from monitoring alerts](screenshots/zammad-incident-tickets.png)

## Incident Simulation Results

The following scenarios were successfully tested:

| Incident | Detection | Zammad ticket |
|---|---|---|
| High container CPU | ContainerHighCPU | Created |
| High container memory | ContainerHighMemory | Created |
| cAdvisor exporter outage | CadvisorDown | Created |

### Example Incident Workflow

1. A monitored container experiences abnormal resource usage or an exporter becomes unavailable.
2. Prometheus evaluates the relevant alert rule.
3. Alertmanager receives and routes the alert.
4. The FastAPI adapter processes the webhook.
5. The adapter submits a ticket request to Zammad.
6. An administrator investigates the incident.
7. Monitoring metrics are checked again to verify recovery.

## Project Environment

The project was developed and tested using:

- Windows 11
- WSL 2 with Ubuntu
- Docker Desktop with the WSL 2 backend
- 16 GB system RAM
- PowerShell
- Git for Windows

## Getting Started

### Prerequisites

Install:

- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [Git](https://git-scm.com/)
- WSL 2 with Ubuntu

### 1. Clone the repository

```powershell
git clone https://github.com/KolaJide/cloud-infrastructure-support-automation.git
cd cloud-infrastructure-support-automation
```

### 2. Configure environment variables

```powershell
Copy-Item .env.example .env
notepad .env
```

Configure the required local Grafana and Zammad environment variables.

Never publish your actual `.env` file or API credentials.

### 3. Start the monitoring stack

Ensure your local Zammad instance is running and its connection settings are configured.

Then run:

```powershell
docker compose config
docker compose up -d
docker compose ps
```

### 4. Access the monitoring services

| Service | Local address |
|---|---|
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |
| Alertmanager | http://localhost:9093 |
| cAdvisor | http://localhost:8080 |
| FastAPI adapter | http://localhost:8000 |

Zammad is accessed separately through its local installation.

## Example Prometheus Alerts

### High CPU

```promql
sum by (name) (
  rate(container_cpu_usage_seconds_total{name!=""}[5m])
) > 0.8
```

### High Memory

```promql
container_memory_working_set_bytes{name!=""} > 1073741824
```

### cAdvisor Availability

```promql
up{job="cadvisor"} == 0
```

## Known Limitations

- The project monitors Docker/Linux container metrics, not full Windows host metrics.
- The disk incident simulation was not completed because the available cAdvisor filesystem metrics did not provide a reliable per-container disk measurement for this test.
- Resolved alerts are currently skipped by the adapter rather than updating the original Zammad ticket.
- Repeated firing notifications may create duplicate tickets.
- This is a local learning and portfolio project, not a production-ready monitoring deployment.

## Security Considerations

- API tokens and passwords are stored in environment variables.
- `.env` is excluded from Git.
- Services bind to localhost by default.
- Never commit credentials, private keys, or production secrets.
- Use appropriate authentication and network restrictions before adapting this project for a production environment.

## Project Progress

- [x] Workstation and Docker environment setup
- [x] Prometheus and Grafana deployment
- [x] cAdvisor container monitoring
- [x] Grafana monitoring dashboard
- [x] Prometheus alert rules
- [x] Alertmanager configuration
- [x] FastAPI webhook adapter
- [x] Zammad API integration
- [x] CPU incident simulation
- [x] Memory incident simulation
- [x] Exporter outage simulation
- [x] Automated ticket creation verified
- [x] Recovery verification
- [ ] Final documentation and screenshots
- [ ] Technical article publication

## Author

Developed as a hands-on Cloud Infrastructure Administration and Support Automation portfolio project.

**Repository:** https://github.com/KolaJide/cloud-infrastructure-support-automation




