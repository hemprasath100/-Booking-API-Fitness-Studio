from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class SignUpIn(BaseModel):
    name: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class ClassOut(BaseModel):
    id: int
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class BookCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr