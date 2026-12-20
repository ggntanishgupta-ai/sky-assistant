from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="SKY Shared Core", version="0.1.0")

class TaskRequest(BaseModel):
    device_id: str = Field(min_length=1, max_length=80)
    task: str = Field(min_length=1, max_length=2000)

@app.get("/health")
def health():
    return {"service": "sky-core", "status": "starting", "time_utc": datetime.now(timezone.utc).isoformat()}

@app.post("/v1/tasks/preview")
def preview_task(request: TaskRequest):
    # Safe preview only: no execution, device access, or external model calls.
    return {
        "accepted": True,
        "mode": "preview_only",
        "device_id": request.device_id,
        "task": request.task,
        "message": "Task received. Execution is disabled until secure pairing and user-confirmation flows are implemented."
    }
