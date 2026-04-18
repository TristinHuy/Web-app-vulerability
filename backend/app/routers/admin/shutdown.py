from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse

router = APIRouter()

@router.post("/admin/shutdown")
def shutdown(request: Request):
    client_ip = request.client.host

    if client_ip != "127.0.0.1":
        raise HTTPException(status_code=403, detail="Access denied")

    return JSONResponse(
        content={"message": "Server đang tắt..."},
        status_code=200
    )