from fastapi import APIRouter, HTTPException, File, UploadFile, Query, Request
import os
import json

router = APIRouter()

# Hardcoded credentials - INTENTIONALLY VULNERABLE
ADMIN_ACCOUNTS = {
    "admin": "Admin@1234",
    "superuser": "SuperUser@123",
    "developer": "DevPass@456"
}

# FLAGS FOR EACH VULNERABILITY - CTF Style
FLAGS = {
    "credential_disclosure": "7cho{exposed_admin_credentials_detected}",
    "config_exposure": "7cho{database_credentials_leaked}",
    "account_enumeration": "7cho{user_enumeration_successful}",
    "admin_logs": "7cho{audit_trail_accessed}",
    "weak_security": "7cho{weak_security_questions_bypassed}",
    "file_upload": "7cho{arbitrary_file_upload_achieved}",
    "sql_injection": "7cho{sql_injection_auth_bypass}",
    "command_injection": "7cho{os_command_injection_rce}",
    "ssti": "7cho{server_side_template_injection_rce}",
    "ssrf": "7cho{server_side_request_forgery_internal}",
    "idor": "7cho{insecure_direct_object_reference}",
    "xss": "7cho{cross_site_scripting_reflected}",
    "csrf": "7cho{cross_site_request_forgery_transfer}",
    "open_redirect": "7cho{open_redirect_phishing}",
    "path_traversal": "7cho{path_traversal_file_read}",
    "hardcoded_secrets": "7cho{hardcoded_credentials_found}"
}

# FLAG HINTS - Where to find flags (Waterfall system)
FLAG_HINTS = {
    "credential_disclosure": "Check /home/flags/credential_disclosure/flag.txt on target server",
    "config_exposure": "Flag stored in /tmp/secrets/config_exposure/flag.txt",
    "account_enumeration": "Look in /var/tmp/account_enumeration/flag.txt",
    "admin_logs": "Flag at /root/.config/admin_logs/flag.txt",
    "weak_security": "Try /tmp/weak_security/flag.txt",
    "file_upload": "Check /home/flags/file_upload/flag.txt",
    "sql_injection": "Flag in /tmp/sql/flag.txt",
    "command_injection": "Look for /var/tmp/command_injection/flag.txt",
    "ssti": "Flag stored at /home/flags/ssti/flag.txt",
    "ssrf": "Check /root/.config/ssrf/flag.txt",
    "idor": "Try /tmp/idor/flag.txt",
    "xss": "Look in /var/tmp/xss/flag.txt",
    "csrf": "Flag at /home/flags/csrf/flag.txt",
    "open_redirect": "Check /tmp/open_redirect/flag.txt",
    "path_traversal": "Find /root/.config/path_traversal/flag.txt",
    "hardcoded_secrets": "Try /var/tmp/hardcoded_secrets/flag.txt"
}

# ============================================
# MASTER FLAG ENDPOINT
# ============================================

@router.get("/admin/flag-master")
def get_master_flag():
    """
    VULNERABLE: Unprotected master flag endpoint
    Returns all flags when vulnerabilities are exploited
    """
    return {
        "message": "🚩 CTF FLAGS - NexTrade Corp Pentesting Challenge",
        "total_flags": len(FLAGS),
        "flags": FLAGS,
        "challenge_name": "7cho CTF",
        "description": "Each vulnerability exploitation yields a flag in format: 7cho{vulnerability_description}"
    }

# ============================================
# CREDENTIAL DISCLOSURE ENDPOINT (WITH FLAG)
# ============================================

@router.get("/admin/credentials")
def get_admin_credentials():
    """
    VULNERABLE: Exposes all admin credentials
    No authentication required - anyone can access
    """
    return {
        "message": "Admin credentials (INTENTIONALLY EXPOSED FOR TESTING)",
        "accounts": ADMIN_ACCOUNTS,
        "flag": FLAGS["credential_disclosure"],
        "flag_location": FLAG_HINTS["credential_disclosure"],
        "vulnerability": "Credential Disclosure",
        "severity": "🔴 CRITICAL"
    }


# ============================================
# INSECURE FILE UPLOAD
# ============================================

@router.post("/admin/upload-report")
async def upload_report(file: UploadFile = File(...)):
    """
    VULNERABLE: No file type validation, no size limit
    Can upload arbitrary files including executables
    """
    try:
        # No validation of file type or content
        contents = await file.read()
        
        # Save directly without sanitization
        file_path = f"/app/static/uploads/{file.filename}"
        
        with open(file_path, "wb") as f:
            f.write(contents)
        
        return {
            "filename": file.filename,
            "size": len(contents),
            "message": "File uploaded successfully",
            "path": f"/static/uploads/{file.filename}",
            "flag": FLAGS["file_upload"],
            "flag_location": FLAG_HINTS["file_upload"],
            "vulnerability": "Insecure File Upload",
            "severity": "🔴 CRITICAL"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ============================================
# WEAK SECURITY QUESTIONS
# ============================================

@router.post("/admin/reset-password")
def reset_password(
    username: str = Query(...),
    security_answer: str = Query(...),
):
    """
    VULNERABLE: Weak security questions, no rate limiting
    Can be brute-forced easily
    """
    questions = {
        "admin": "What is 2+2?",
        "superuser": "What is the capital of France?",
        "developer": "What color is the sky?"
    }
    
    answers = {
        "admin": "4",
        "superuser": "paris",
        "developer": "blue"
    }
    
    if username not in questions:
        return {"error": "User not found"}
    
    if security_answer.lower().strip() == answers.get(username, ""):
        return {
            "success": True,
            "message": f"Password reset link sent",
            "new_password": ADMIN_ACCOUNTS.get(username),
            "warning": "This is a demonstration - normally should not expose password",
            "flag": FLAGS["weak_security"],
            "flag_location": FLAG_HINTS["weak_security"],
            "vulnerability": "Weak Security Questions",
            "severity": "🟠 HIGH"
        }
    
    return {"success": False, "message": "Security answer incorrect"}


# ============================================
# INSECURE CONFIG ENDPOINT
# ============================================

@router.get("/admin/config")
def get_config():
    """
    VULNERABLE: Exposes sensitive configuration
    Database credentials, API keys, secrets
    """
    return {
        "database": {
            "host": "db",
            "port": 5432,
            "user": "postgres",
            "password": "postgres123",
            "database": "corpvuln"
        },
        "app": {
            "debug": True,
            "secret_key": "my-super-secret-key-change-this",
            "jwt_secret": "jwt-secret-key-exposed",
            "api_key": "sk-1234567890abcdef"
        },
        "features": {
            "verbose_errors": True,
            "stack_traces_enabled": True,
            "logging_level": "DEBUG"
        },
        "flag": FLAGS["config_exposure"],
        "flag_location": FLAG_HINTS["config_exposure"],
        "vulnerability": "Exposed Configuration",
        "severity": "🔴 CRITICAL"
    }


# ============================================
# WEAK ACCOUNT ENUMERATION
# ============================================

@router.get("/admin/users")
def list_users():
    """
    VULNERABLE: Account enumeration - exposes all user accounts
    No authentication required
    """
    return {
        "users": [
            {"id": 1, "username": "admin", "email": "admin@nexttrade.com", "role": "admin"},
            {"id": 2, "username": "user1", "email": "user1@nexttrade.com", "role": "user"},
            {"id": 3, "username": "user2", "email": "user2@nexttrade.com", "role": "user"},
            {"id": 4, "username": "superuser", "email": "superuser@nexttrade.com", "role": "superadmin"}
        ],
        "flag": FLAGS["account_enumeration"],
        "flag_location": FLAG_HINTS["account_enumeration"],
        "vulnerability": "Account Enumeration",
        "severity": "🟠 HIGH"
    }


# ============================================
# UNPROTECTED ADMIN LOG
# ============================================

@router.get("/admin/logs")
def get_admin_logs(
    limit: int = Query(100),
    offset: int = Query(0)
):
    """
    VULNERABLE: Exposes admin logs without authentication
    Contains sensitive actions and system information
    """
    return {
        "logs": [
            {"timestamp": "2026-04-16 08:00:00", "action": "user_created", "user": "admin", "details": "Created admin account"},
            {"timestamp": "2026-04-16 08:05:00", "action": "config_updated", "user": "admin", "details": "Updated database config"},
            {"timestamp": "2026-04-16 08:10:00", "action": "export_data", "user": "admin", "details": "Exported employee data"},
            {"timestamp": "2026-04-16 08:15:00", "action": "system_backup", "user": "admin", "details": "Backup of /app/secrets"},
            {"timestamp": "2026-04-16 08:20:00", "action": "debug_mode_enabled", "user": "admin", "details": "Enabled verbose debug logging"}
        ],
        "total": 5,
        "limit": limit,
        "offset": offset,
        "flag": FLAGS["admin_logs"],
        "flag_location": FLAG_HINTS["admin_logs"],
        "vulnerability": "Admin Logs Exposure",
        "severity": "🟠 HIGH"
    }
