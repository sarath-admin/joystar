
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class Booking(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None
    course_id: str
    preferred_date: Optional[datetime] = None
    created_at: Optional[datetime] = None

class Contact(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    message: str
    phone: Optional[str] = None
    created_at: Optional[datetime] = None
