"""Run this once to create a sample user and sample classes."""

from sqlmodel import SQLModel, Session, select
from database import engine
from models import User, FitnessClass
from auth import get_password_hash
from datetime import datetime
from zoneinfo import ZoneInfo  # ✅ Correct import

IST = ZoneInfo("Asia/Kolkata")  # ✅ Correct variable name

# Create tables if not exist
SQLModel.metadata.create_all(engine)

with Session(engine) as session:
    # Add test user
    if not session.exec(select(User).where(User.email == "test@example.com")).first():
        u = User(
            name="Test User",
            email="test@example.com",
            hashed_password=get_password_hash("password123")
        )
        session.add(u)

    # Add sample classes
    now = datetime.now(IST)
    c1 = FitnessClass(
        name="HIIT Session",
        date_time=now,
        instructor="Jane Smith",
        available_slots=10
    )
    c2 = FitnessClass(
        name="Yoga Flow",
        date_time=now.replace(hour=18),
        instructor="John Doe",
        available_slots=20
    )

    session.add_all([c1, c2])
    session.commit()

    print("✅ Seeded DB with test user and sample classes.")
