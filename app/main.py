# Main.py
from fastapi import FastAPI
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.database import SessionLocal
from app.schemas import UserResponse, UserCreate, TasksResponse
from app.models import Users, Tasks

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello Lola !"}


@app.get("/users", response_model=list[UserResponse])
def get_users() -> list[UserResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Users)
        )

        users = result.all()

    return users

@app.get("/users/{user_name}", response_model=UserResponse)
def get_user(user_name: str) -> UserResponse:
    with SessionLocal() as session:
        result = session.scalars(
            select(Users).where(Users.name == user_name.capitalize())
        )

        user = result.one_or_none()

    return user

@app.post("/users")
def create_user(user: UserCreate):
    with SessionLocal.begin() as session:
        new_user = Users(
            name=user.name,
            role=user.role
        )

        session.add(new_user)
        session.flush()

        return {
            "message": "User created successfully!",
            "id": new_user.id,
            "name": new_user.name,
            "role": new_user.role
        }

@app.get("/tasks", response_model=list[TasksResponse])
def get_tasks() -> list[TasksResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Tasks).options(
                selectinload(Tasks.project),
                selectinload(Tasks.status_value),
                selectinload(Tasks.priority_value)
            )
        )

        tasks = result.all()

    return tasks