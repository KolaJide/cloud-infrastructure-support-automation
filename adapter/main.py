
import os

import httpx
from fastapi import FastAPI, Request, HTTPException

app = FastAPI(title="Cloud Support Automation Adapter")

ZAMMAD_URL = os.getenv("ZAMMAD_URL", "").rstrip("/")
ZAMMAD_API_TOKEN = os.getenv("ZAMMAD_API_TOKEN", "")
ZAMMAD_CUSTOMER_EMAIL = os.getenv("ZAMMAD_CUSTOMER_EMAIL", "")


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "service": "Cloud Support Automation Adapter"
    }


@app.post("/webhook")
async def receive_alert(request: Request):
    alert_data = await request.json()
    created_tickets = []

    async with httpx.AsyncClient(timeout=15.0) as client:
        for alert in alert_data.get("alerts", []):
            labels = alert.get("labels", {})
            annotations = alert.get("annotations", {})

            alert_name = labels.get("alertname", "Unknown alert")
            severity = labels.get("severity", "unknown")
            summary = annotations.get("summary", alert_name)
            description = annotations.get(
                "description", "No description provided."
            )
            status = alert.get("status", "firing")

            if status == "resolved":
                continue

            if not ZAMMAD_URL or not ZAMMAD_API_TOKEN:
                raise HTTPException(
                    status_code=500,
                    detail="Zammad connection settings are missing."
                )

            ticket_data = {
                "title": f"[{severity.upper()}] {summary}",
                "group": "Users",
                "customer": ZAMMAD_CUSTOMER_EMAIL,
                "article": {
                    "subject": f"Monitoring alert: {alert_name}",
                    "body": (
                        f"Alert: {alert_name}\n"
                        f"Severity: {severity}\n"
                        f"Status: {status}\n\n"
                        f"Description: {description}"
                    ),
                    "type": "note",
                    "internal": True
                }
            }

            response = await client.post(
                f"{ZAMMAD_URL}/api/v1/tickets",
                json=ticket_data,
                headers={
                    "Authorization": f"Token token={ZAMMAD_API_TOKEN}"
                }
            )

            if response.status_code not in (200, 201):
                raise HTTPException(
                    status_code=502,
                    detail="Zammad rejected the ticket request."
                )

            created_tickets.append(response.json().get("id"))

    return {
        "status": "received",
        "tickets_created": created_tickets
    }
