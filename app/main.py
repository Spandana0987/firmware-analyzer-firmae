from fastapi import FastAPI, HTTPException, BackgroundTasks
from uuid import uuid4

from app.models import (
    AnalyzeFirmwareRequest,
    AnalyzeFirmwareResponse,
    StatusResponse
)
from app.state import tasks
from app.tasks import run_firmae_analysis

app = FastAPI(
    title="Firmware Analyzer Service",
    version="1.0.0"
)

# Health Check
@app.get("/health")
def health():
    return {"status": "healthy"}

# Submit Firmware Analysis
@app.post("/analyze_firmware", response_model=AnalyzeFirmwareResponse)
def analyze_firmware(
    request: AnalyzeFirmwareRequest,
    background_tasks: BackgroundTasks
):
    task_id = str(uuid4())

    tasks[task_id] = {
        "task_id": task_id,
        "status": "pending",
        "progress": 0,
        "eta": None,
        "results": None,
        "error": None,
        "workdir": f"data/tasks/{task_id}",
        "firmware_url": request.firmware_url,
    }

    background_tasks.add_task(run_firmae_analysis, task_id)

    return {
        "task_id": task_id,
        "status": "accepted",
        "message": "Firmware analysis queued"
    }

# Check Analysis Status
@app.get("/status/{task_id}", response_model=StatusResponse)
def get_status(task_id: str):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="task_id not found")

    return tasks[task_id]
