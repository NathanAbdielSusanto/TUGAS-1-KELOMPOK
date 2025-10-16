from pydantic import BaseModel, EmailStr

# Models
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str

class ProfileUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None

# Dummy data
users = [
    {"email": "user1@example.com", "password": "pass123", "name": "User One", "role": "user"},
    {"email": "admin@example.com", "password": "admin123", "name": "Admin", "role": "admin"},
]

items = [
    {"id": 1, "name": "Laptop", "price": 12500000},
    {"id": 2, "name": "Headphones", "price": 350000},
    {"id": 3, "name": "Notebook", "price": 25000},
]

# Helper
def get_user(email: str):
    for u in users:
        if u["email"] == email:
            return u
    return None
