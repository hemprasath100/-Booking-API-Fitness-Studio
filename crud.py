from sqlmodel import select
from sqlmodel import Session
from models import User, FitnessClass, Booking
from auth import get_password_hash
from typing import Optional

# user
def create_user(session: Session, name: str, email: str, password: str) -> User:
    hashed = get_password_hash(password)
    user = User(name=name, email=email, hashed_password=hashed)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user

# classes
def create_class(session: Session, name: str, date_time, instructor: str, slots: int) -> FitnessClass:
    fc = FitnessClass(name=name, date_time=date_time, instructor=instructor, available_slots=slots)
    session.add(fc)
    session.commit()
    session.refresh(fc)
    return fc

def list_upcoming_classes(session: Session):
    statement = select(FitnessClass).order_by(FitnessClass.date_time)
    return session.exec(statement).all()

# booking
def book_class(session: Session, class_id: int, user: User, client_name: str, client_email: str) -> Booking:
    fc = session.get(FitnessClass, class_id)
    if not fc:
        raise ValueError("Class not found")
    if fc.available_slots <= 0:
        raise ValueError("No available slots")
    # create booking
    booking = Booking(class_id=class_id, user_id=user.id, client_name=client_name, client_email=client_email)
    fc.available_slots -= 1
    session.add(booking)
    session.add(fc)
    session.commit()
    session.refresh(booking)
    return booking

def list_user_bookings(session: Session, user: User):
    statement = select(Booking).where(Booking.user_id == user.id)
    return session.exec(statement).all()