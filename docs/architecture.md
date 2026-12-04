# Architecture

## Phase 1
- Docker Compose starts Prometheus and Grafana.
- Prometheus scrapes its own metrics so collection can be verified immediately.
- Grafana connects to Prometheus through a provisioned data source.
- Named Docker volumes retain Prometheus and Grafana data across restarts.

## Target architecture
Windows 11 host -> Windows Exporter -> Prometheus -> Grafana
Prometheus alert rules -> Alertmanager -> Python webhook adapter -> Zammad

## Why a webhook adapter?
Alertmanager sends a notification payload designed for alert routing. Zammad's ticket API expects a ticket-specific request body. The adapter maps alert labels and annotations into ticket fields, handles authentication and helps prevent duplicate tickets.

## Windows metrics note
The monitoring stack runs in Linux containers under Docker Desktop. A Node Exporter container would normally expose metrics from its Linux container/VM environment, not the complete Windows host. This lab therefore uses Windows Exporter installed directly on Windows.
