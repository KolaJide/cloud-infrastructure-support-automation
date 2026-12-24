from fastapi import FastAPI, Request

app = FastAPI(title="Cloud Support Automation Adapter")


@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "service": "Cloud Support Automation Adapter"
    }


@app.post("/webhook")
async def receive_alert(request: Request):
    alert_data = await request.json()

    print("Alert received:")
    print(alert_data)

    return {
        "status": "received",
        "message": "Alert successfully received"
    }
