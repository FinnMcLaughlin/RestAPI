# Main.py
from fastapi import FastAPI
from sqlalchemy import select, update, true
from sqlalchemy.orm import selectinload
from app.database import SessionLocal
from app.schemas import UserResponse, UserCreate, ProjectResponse, TasksResponse
from app.models import Users, Projects, Tasks

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello Lola !"}


@app.get("/users", response_model=list[UserResponse])
def get_users(name: str | None = None, role: str | None = None) -> list[UserResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Users).where(
                Users.name.ilike(name) if name is not None else true(),
                Users.role.ilike(role) if role is not None else true()
            )
        )

        user = result.all()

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

@app.get("/projects", response_model=list[ProjectResponse])
def get_projects() -> list[ProjectResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Projects)
        )

        projects = result.all()

    return projects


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

@app.get("/tasks/project/{project_name}", response_model=list[TasksResponse])
def get_task(project_name: str) -> list[TasksResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Tasks).options(
                selectinload(Tasks.project),
                selectinload(Tasks.status_value),
                selectinload(Tasks.priority_value)
            ).where(
                Tasks.project.has(
                    Projects.name.ilike(project_name)
                )
            )
        )

        tasks = result.all()

    return tasks