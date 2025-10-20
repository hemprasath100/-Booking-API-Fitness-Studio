from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(index=True, unique=True)
    hashed_password: str
    bookings: List["Booking"] = Relationship(back_populates="user")

class FitnessClass(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    date_time: datetime
    instructor: str
    available_slots: int
    bookings: List["Booking"] = Relationship(back_populates="fitness_class")

class Booking(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    class_id: int = Field(foreign_key="fitnessclass.id")
    user_id: int = Field(foreign_key="user.id")
    client_name: str
    client_email: str

    fitness_class: Optional[FitnessClass] = Relationship(back_populates="bookings")
    user: Optional[User] = Relationship(back_populates="bookings")