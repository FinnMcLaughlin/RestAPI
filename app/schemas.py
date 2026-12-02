from pydantic import BaseModel

class UserResponse(BaseModel):
    name: str
    role: str

class UserCreate(BaseModel):
    name: str
    role: str