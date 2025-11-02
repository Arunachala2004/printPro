from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from uuid import UUID
from app.models import RoleEnum

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[RoleEnum] = RoleEnum.student

class Token(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    role: RoleEnum
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class FileOut(BaseModel):
    id: UUID
    user_id: UUID
    file_name: str
    file_path: str
    mime_type: str
    size: int
    uploaded_at: datetime
    status: str

    class Config:
        from_attributes = True

class PrintJobCreate(BaseModel):
    file_id: UUID
    job_name: str
    pages: Optional[int] = None
    copies: int = 1
    priority: str = "medium"

class PrintJobOut(BaseModel):
    id: UUID
    user_id: UUID
    file_id: UUID
    printer_id: Optional[str]
    job_name: str
    pages: Optional[int]
    copies: int
    priority: str
    status: str
    estimated_time: Optional[int]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
