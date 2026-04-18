from fastapi import APIRouter, Form, Request
from fastapi.responses import JSONResponse, RedirectResponse
from app.db import get_raw_connection
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

# CTF FLAGS
FLAGS = {
    "sql_injection": "7cho{sql_injection_auth_bypass}",
    "csrf": "7cho{cross_site_request_forgery_transfer}",
    "open_redirect": "7cho{open_redirect_phishing}"
}

# FLAG HINTS
FLAG_HINTS = {
    "sql_injection": "Check /tmp/sql/flag.txt on target server",
    "csrf": "Flag stored in /home/flags/csrf/flag.txt",
    "open_redirect": "Look in /tmp/open_redirect/flag.txt"
}

# SQL Injection
@router.post("/login")
async def login(
    username: str = Form(...),
    password: str = Form(...),
):
    conn = get_raw_connection()
    cursor = conn.cursor()

    # SQL Injection
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"

    try:
        cursor.execute(query)
        user = cursor.fetchone()
    except Exception as e:
        cursor.close()
        conn.close()
        return JSONResponse(
            status_code=500,
            content={"error": str(e)}
        )

    cursor.close()
    conn.close()

    if user:
        return JSONResponse(content={
            "success": True,
            "user": {
                "id":       user[0],
                "username": user[1],
                "email":    user[4],
                "role":     user[3],
                "name":     user[1],  # Use username as display name
            },
            "message": "Đăng nhập thành công",
            "flag": FLAGS["sql_injection"],
            "flag_location": FLAG_HINTS["sql_injection"],
            "vulnerability": "SQL Injection",
            "severity": "🔴 CRITICAL"
        })
    else:
        return JSONResponse(
            status_code=401,
            content={"success": False, "message": "Sai tên đăng nhập hoặc mật khẩu"}
        )


# Register New User
@router.post("/register")
async def register(
    username: str = Form(...),
    password: str = Form(...),
    email: str = Form(...),
):
    logger.info(f"Register attempt: username={username}, email={email}")
    conn = get_raw_connection()
    cursor = conn.cursor()

    try:
        # Check if username exists
        cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            logger.warning(f"Username already exists: {username}")
            return JSONResponse(
                status_code=400,
                content={"success": False, "message": "Tên đăng nhập đã tồn tại"}
            )

        # Insert new user
        logger.info(f"Inserting new user: {username}")
        cursor.execute(
            "INSERT INTO users (username, password, email, role) VALUES (%s, %s, %s, %s) RETURNING id, username, email, role",
            (username, password, email, "employee")
        )
        user = cursor.fetchone()
        logger.info(f"Insert result: {user}")
        
        if not user:
            conn.rollback()
            cursor.close()
            conn.close()
            logger.error("Failed to fetch inserted user")
            return JSONResponse(
                status_code=500,
                content={"error": "Failed to create user"}
            )
        
        conn.commit()
        cursor.close()
        conn.close()
        logger.info(f"User registered successfully: {username}")

        return JSONResponse(content={
            "success": True,
            "user": {
                "id":       user[0],
                "username": user[1],
                "email":    user[2],
                "role":     user[3],
                "name":     user[1],
            },
            "message": "Đăng ký thành công"
        })

    except Exception as e:
        logger.error(f"Registration error: {str(e)}", exc_info=True)
        try:
            conn.rollback()
        except:
            pass
        cursor.close()
        conn.close()
        
        error_message = str(e)
        if "duplicate key value" in error_message or "unique" in error_message.lower():
            return JSONResponse(
                status_code=400,
                content={"error": "Tên đăng nhập hoặc email đã tồn tại"}
            )
        
        return JSONResponse(
            status_code=500,
            content={"error": "Đăng ký thất bại: " + error_message}
        )


#CSRF
@router.post("/transfer")
async def transfer(
    from_account: str = Form(...),
    to_account:   str = Form(...),
    amount:       int = Form(...),
):
   
    conn = get_raw_connection()
    cursor = conn.cursor()

    try:
       
        cursor.execute(
            "SELECT id, balance, owner_name FROM accounts WHERE account_number = %s",
            (from_account,)
        )
        source = cursor.fetchone()

        if not source:
            return JSONResponse(status_code=404, content={"error": "Tài khoản nguồn không tồn tại"})

        if source[1] < amount:
            return JSONResponse(status_code=400, content={"error": "Số dư không đủ"})

        
        cursor.execute(
            "SELECT id, owner_name FROM accounts WHERE account_number = %s",
            (to_account,)
        )
        dest = cursor.fetchone()

        if not dest:
            return JSONResponse(status_code=404, content={"error": "Tài khoản đích không tồn tại"})

      
        cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_number = %s",
            (amount, from_account)
        )
        cursor.execute(
            "UPDATE accounts SET balance = balance + %s WHERE account_number = %s",
            (amount, to_account)
        )
        conn.commit()

        return JSONResponse(content={
            "success": True,
            "message": f"Chuyển {amount:,} VNĐ từ {source[2]} sang {dest[1]} thành công",
            "from":    from_account,
            "to":      to_account,
            "amount":  amount,
            "flag": FLAGS["csrf"],
            "flag_location": FLAG_HINTS["csrf"],
            "vulnerability": "CSRF (Cross-Site Request Forgery)",
            "severity": "🟠 HIGH"
        })

    except Exception as e:
        conn.rollback()
        return JSONResponse(status_code=500, content={"error": str(e)})
    finally:
        cursor.close()
        conn.close()


# OPen Redirect
@router.get("/redirect")
async def open_redirect(next: str = "/dashboard"):
    return JSONResponse(content={
        "redirect_to": next,
        "status": "redirecting",
        "flag": FLAGS["open_redirect"],
        "flag_location": FLAG_HINTS["open_redirect"],
        "vulnerability": "Open Redirect",
        "severity": "🟡 MEDIUM",
        "note": "In real browser, this would redirect to: " + next
    })