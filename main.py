from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from models import users, items, LoginRequest, TokenResponse, ProfileUpdate, get_user
from auth import create_token, verify_token_from_header
import os

app = FastAPI(title="JWT Marketplace API Modular")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
@app.post("/auth/login", response_model=TokenResponse)
def login(body: LoginRequest):
    user = get_user(body.email)
    if not user or user["password"] != body.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access = create_token(user["email"], user["role"])
    refresh = create_token(user["email"], user["role"], refresh=True)
    return {"access_token": access, "refresh_token": refresh}

@app.post("/auth/refresh", response_model=TokenResponse)
def refresh_token(request: Request):
    payload = verify_token_from_header(request)
    if payload.get("type") != "refresh":
        raise HTTPException(status_code=403, detail="Invalid token type")
    user = get_user(payload["sub"])
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    access = create_token(user["email"], user["role"])
    refresh = create_token(user["email"], user["role"], refresh=True)
    return {"access_token": access, "refresh_token": refresh}

@app.get("/items")
def get_items():
    return {"items": items}

@app.put("/profile")
def update_profile(body: ProfileUpdate, request: Request):
    payload = verify_token_from_header(request)
    if payload["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admin can update profile")
    user = get_user(payload["sub"])
    if body.name:
        user["name"] = body.name
    if body.email:
        user["email"] = body.email
    return {"message": "Profile updated", "profile": {"name": user['name'], "email": user['email']}}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.exception_handler(HTTPException)
def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})
