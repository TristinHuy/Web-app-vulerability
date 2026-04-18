from fastapi import APIRouter, HTTPException
from app.db import get_raw_connection

router = APIRouter()

# CTF FLAGS
FLAGS = {
    "idor": "7cho{insecure_direct_object_reference}"
}

# FLAG HINTS
FLAG_HINTS = {
    "idor": "Check /tmp/idor/flag.txt"
}


@router.get("/")
async def get_profile(id: int):
    """Vulnerable IDOR profile endpoint: trả về profile người dùng theo id mà không kiểm tra quyền."""
    conn = get_raw_connection()
    cursor = conn.cursor()

    try:
        query = "SELECT id, username, email, role, created_at FROM users WHERE id = %s"
        cursor.execute(query, (id,))
        row = cursor.fetchone()
    except Exception as exc:
        cursor.close()
        conn.close()
        raise HTTPException(status_code=500, detail=str(exc))

    cursor.close()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "id": row[0],
        "username": row[1],
        "email": row[2],
        "role": row[3],
        "created_at": str(row[4]) if row[4] is not None else None,
        "flag": FLAGS["idor"],
        "flag_location": FLAG_HINTS["idor"],
        "vulnerability": "Insecure Direct Object Reference (IDOR)",
        "severity": "🟠 HIGH"
    }
