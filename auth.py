import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, Request
from models import get_user
import os

JWT_SECRET = os.getenv("JWT_SECRET", "supersecretkey")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 15
REFRESH_TOKEN_EXPIRE_DAYS = 7

def create_token(email, role, exp_minutes=None, exp_days=None, refresh=False):
    now = datetime.utcnow()
    if refresh:
        exp = now + timedelta(days=exp_days or REFRESH_TOKEN_EXPIRE_DAYS)
    else:
        exp = now + timedelta(minutes=exp_minutes or ACCESS_TOKEN_EXPIRE_MINUTES)
    payload = {
        "sub": email,
        "role": role,
        "exp": int(exp.timestamp()),
        "type": "refresh" if refresh else "access"
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=ALGORITHM)

def decode_token(token):
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

def verify_token_from_header(request: Request):
    auth = request.headers.get("Authorization")
    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid Authorization header")
    token = auth.split(" ", 1)[1].strip()
    payload = decode_token(token)
    user = get_user(payload["sub"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return payload
