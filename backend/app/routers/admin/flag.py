from fastapi import APIRouter, Request, HTTPException

router = APIRouter()

FLAG_PATH = "/flag.txt" 

@router.get("/admin/flag")
def read_flag(request: Request):
    client_ip = request.client.host

    # Chỉ cho localhost truy cập
    if client_ip not in ("127.0.0.1", "localhost"):
        raise HTTPException(status_code=403, detail="Forbidden")

    try:
        with open(FLAG_PATH, "r") as f:
            flag = f.read()
        return {"flag": flag}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))