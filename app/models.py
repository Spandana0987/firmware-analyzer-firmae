from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, List

class AnalyzeFirmwareRequest(BaseModel):
    device_ip: str = Field(..., example="192.168.1.10")
    device_mac: str = Field(..., example="AA:BB:CC:DD:EE:FF")
    firmware_version: str = Field(..., min_length=1, max_length=50, example="1.2.3")
    firmware_url: HttpUrl

class AnalyzeFirmwareResponse(BaseModel):
    task_id: str
    status: str
    message: str

class StatusResponse(BaseModel):
    task_id: str
    status: str
    progress: int
    eta: Optional[str] = None
    results: Optional[dict] = None
    error: Optional[str] = None
