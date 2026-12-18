from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

devices = [
    {"id": 1, "name": "fw-hq-01", "ip": "10.0.0.1", "status": "online"},
    {"id": 2, "name": "fw-branch-02", "ip": "10.0.0.2", "status": "offline"},
    {"id": 3, "name": "sw-core-01", "ip": "10.0.0.10", "status": "online"},
]

class DeviceCreate(BaseModel):
    name: str
    ip: str
    status: str="online"

@app.get("/devices")
def get_devices():
    return devices

@app.get("/devices/{device_id}")
def get_device(device_id: int):
    for device in devices:
        if device["id"] == device_id:
            return device
    raise HTTPException(status_code=404, detail="Device not found")

@app.post("/devices", status_code=201)
def create_device(device: DeviceCreate):
    new_id = max(device["id"] for device in devices) + 1 if devices else 1
    new_device = {
        "id": new_id,
        "name": device.name,
        "ip": device.ip,
        "status": device.status,
    }
    devices.append(new_device)
    return new_device

# Next: Day 2 新增 GET /devices/{device_id} 單筆查詢，並把專案推上 Github