from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import SQLModel, Session, select
from database import engine, get_session
from auth import create_access_token, verify_password, get_current_user, get_password_hash
from crud import create_user, create_class, list_upcoming_classes, book_class, list_user_bookings
from schemas import SignUpIn, Token, ClassCreate, ClassOut, BookCreate
from models import User, FitnessClass, Booking
from datetime import datetime
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")

app = FastAPI(title="Starlabs Fitness Booking API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict later to ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def read_root():
    return {"message": "Fitness Booking API is running! Visit /docs to test endpoints."}

@app.post("/signup", response_model=Token)
def signup(payload: SignUpIn, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == payload.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = create_user(session, payload.name, payload.email, payload.password)
    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/login", response_model=Token)
def login(payload: SignUpIn, session: Session = Depends(get_session)):
    user = session.exec(select(User).where(User.email == payload.email)).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.email})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/classes", response_model=ClassOut)
def create_fitness_class(payload: ClassCreate, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    dt = payload.dateTime
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=ZoneInfo("UTC"))
    dt_ist = dt.astimezone(IST)
    fc = create_class(session, name=payload.name, date_time=dt_ist, instructor=payload.instructor, slots=payload.availableSlots)
    return {
        "id": fc.id,
        "name": fc.name,
        "dateTime": fc.date_time,
        "instructor": fc.instructor,
        "availableSlots": fc.available_slots,
    }

@app.get("/classes")
def get_classes(session: Session = Depends(get_session)):
    classes = list_upcoming_classes(session)
    return [
        {
            "id": c.id,
            "name": c.name,
            "dateTime": c.date_time,
            "instructor": c.instructor,
            "availableSlots": c.available_slots,
        }
        for c in classes
    ]

@app.post("/book")
def book(payload: BookCreate, current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    try:
        booking = book_class(session, class_id=payload.class_id, user=current_user, client_name=payload.client_name, client_email=payload.client_email)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    fc = session.get(FitnessClass, booking.class_id)
    return {
        "booking_id": booking.id,
        "class_id": booking.class_id,
        "class_name": fc.name,
        "class_dateTime": fc.date_time,
        "instructor": fc.instructor,
        "client_name": booking.client_name,
        "client_email": booking.client_email
    }

@app.get("/bookings")
def my_bookings(current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    bookings = list_user_bookings(session, current_user)
    out = []
    for b in bookings:
        fc = session.get(FitnessClass, b.class_id)
        out.append({
            "booking_id": b.id,
            "class_id": fc.id,
            "name": fc.name,
            "dateTime": fc.date_time,
            "instructor": fc.instructor,
            "client_name": b.client_name,
            "client_email": b.client_email,
        })
    return out

# Optional health check
@app.get("/health")
def health_check():
    return {"status": "API is healthy", "timestamp": datetime.now(IST)}
