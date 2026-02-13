import json
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.router import route_request

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


class PromptRequest(BaseModel):
    prompt: str


@app.post("/generate")
async def generate(request: PromptRequest):
    return await route_request(request.prompt)



@app.get("/stats")
def get_stats():
    try:
        with open("usage_logs.json", "r") as f:
            logs = json.load(f)
    except:
        raise HTTPException(status_code=404, detail="No logs found")

    def _to_float(x):
        return float(x) if x is not None else 0.0
    total_cost = sum(_to_float(log.get("cost")) for log in logs if log.get("status") == "success")
    total_tokens = sum(int(log.get("tokens", 0) or 0) for log in logs if log.get("status") == "success")

    return {
        "total_requests": len(logs),
        "total_tokens": total_tokens,
        "total_cost": round(total_cost, 6)
    }

@app.get("/", response_class=HTMLResponse)
async def home():
    with open("frontend/index.html", "r") as f:
        return f.read()

@app.get("/health")
def provider_health():
    import json

    try:
        with open("usage_logs.json", "r") as f:
            logs = json.load(f)
    except:
        return {"providers": []}

    providers = {}

    for log in logs:
        name = log.get("provider")
        status = log.get("status")

        if name not in providers:
            providers[name] = "healthy"

        if status == "failed":
            providers[name] = "unhealthy"

    return {"providers": providers}

@app.get("/provider-usage")
def provider_usage():
    import json

    try:
        with open("usage_logs.json", "r") as f:
            logs = json.load(f)
    except:
        return {"providers": {}}

    providers = {}

    for log in logs:
        name = log.get("provider")
        status = log.get("status")

        if name not in providers:
            providers[name] = {
                "success": 0,
                "fail": 0,
                "total_latency": 0,
                "cost": 0
            }

        if status == "success":
            providers[name]["success"] += 1
            providers[name]["total_latency"] += log.get("timeTaken", 0)
            providers[name]["cost"] += float(log.get("cost", 0))
        else:
            providers[name]["fail"] += 1

    # Calculate derived metrics
    for name, data in providers.items():
        total_requests = data["success"] + data["fail"]
        data["success_rate"] = round(
            (data["success"] / total_requests) * 100, 2
        ) if total_requests > 0 else 0

        data["avg_latency"] = round(
            data["total_latency"] / data["success"], 3
        ) if data["success"] > 0 else 0

    return {"providers": providers}


@app.get("/history")
def request_history():
    import json

    try:
        with open("usage_logs.json", "r") as f:
            logs = json.load(f)
    except:
        return {"history": []}

    # Only successful ones
    successful_logs = [
        log for log in logs if log.get("status") == "success"
    ]

    # Get last 5
    last_five = successful_logs[-5:]

    return {"history": last_five}
