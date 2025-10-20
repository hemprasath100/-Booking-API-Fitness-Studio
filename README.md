
# Project Title

A FastAPI backend for managing a fitness class booking system. Users can sign up, log in, view available classes, create classes (for instructors/admins), and book classes. Uses SQLModel with SQLite for database management.

Features: 

    User authentication with JWT tokens

    Password hashing using passlib

    CRUD operations for fitness classes

    Booking classes for clients

    List user bookings

    Timezone support (IST)

Tech Stack:

    Backend: FastAPI

    Database: SQLite + SQLModel

    Authentication: JWT tokens, Password hashing (bcrypt)

    Python Version: 3.12

    Dependencies: listed in requirements.txt

Setup Instructions

    Clone the repository

        git clone <your-repo-url>
        cd fitness-api


    Create a virtual environment

        python -m venv .venv


    Activate the virtual environment

        Windows (PowerShell)

            .venv\Scripts\Activate.ps1


        Windows (cmd)

            .venv\Scripts\activate


        Linux/Mac

            source .venv/bin/activate


    Install dependencies

        pip install -r requirements.txt


    Run database migrations / create tables

        Tables are automatically created on startup using SQLModel.

    Seed sample data (optional)

        python seed.py


    Run the FastAPI server

        python -m uvicorn main:app --reload


    The API will be available at:

        http://127.0.0.1:8000

API Endpoints
    Authentication

        POST /signup – Create a new user

            Request body:

                {
                "name": "John Doe",
                "email": "john@example.com",
                "password": "password123"
                }


            Response:

                {
                "access_token": "<JWT_TOKEN>",
                "token_type": "bearer"
                }


        POST /login – Login user

            Request body same as /signup

            Response:

                {
                "access_token": "<JWT_TOKEN>",
                "token_type": "bearer"
                }

    Classes

        POST /classes – Create a fitness class

            Auth required

            Request body:

                {
                "name": "Yoga Class",
                "dateTime": "2025-10-21T10:00:00",
                "instructor": "Alice",
                "availableSlots": 10
                }


            Response:

            {
            "id": 1,
            "name": "Yoga Class",
            "dateTime": "2025-10-21T15:30:00+05:30",
            "instructor": "Alice",
            "availableSlots": 10
            }


        GET /classes – List upcoming classes

    Bookings

        POST /book – Book a class

            Auth required

            Request body:

            {
            "class_id": 1,
            "client_name": "John Doe",
            "client_email": "john@example.com"
            }


            Response:

            {
            "booking_id": 1,
            "class_id": 1,
            "class_name": "Yoga Class",
            "class_dateTime": "2025-10-21T15:30:00+05:30",
            "instructor": "Alice",
            "client_name": "John Doe",
            "client_email": "john@example.com"
            }


        GET /bookings – List bookings for the logged-in user

    Environment Variables

    (Optional) You can configure a .env file for secrets, e.g., JWT secret:

        SECRET_KEY=<your_secret_key>
        ALGORITHM=HS256
        ACCESS_TOKEN_EXPIRE_MINUTES=30

    Notes

        Timezone is handled in Asia/Kolkata (IST).

        Passwords are limited to 72 bytes due to bcrypt limitations.

        Email validation requires pydantic[email].

    Testing the API

        Open Swagger docs at:

        http://127.0.0.1:8000/docs


        Or Redoc:

        http://127.0.0.1:8000/redoc

    Dependencies
        fastapi
        uvicorn
        sqlmodel
        passlib[bcrypt]
        python-jose
        pydantic[email]

