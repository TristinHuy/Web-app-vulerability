from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
import time

router = APIRouter()

class SleepRequest(BaseModel):
    seconds: int = 1

@router.post("/admin/sleep")
def sleep_api(payload: SleepRequest, request: Request):
    client_ip = request.client.host

    if client_ip != "127.0.0.1":
        raise HTTPException(status_code=403, detail="Access denied")

    sec = max(0, min(payload.seconds, 10))

    time.sleep(sec)

    return {
        "message": f"Server sleep {sec} giây",
        "status": "done"
    }