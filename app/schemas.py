from pydantic import BaseModel


# --- Request Schemas ---
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: str | None = None


class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str
    full_name: str | None = None


# --- Response Schemas ---
class UserResponse(BaseModel):
    username: str
    email: str
    full_name: str | None = None
    disabled: bool = False
