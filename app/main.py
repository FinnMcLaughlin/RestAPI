# Main.py
from fastapi import FastAPI
from sqlalchemy import select, update, true
from sqlalchemy.orm import selectinload
from app.database import SessionLocal
from app.schemas import UserResponse, UserCreate, ProjectResponse, ProjectUpdate, TasksResponse, TasksUpdate, \
    PriorityResponse, StatusResponse
from app.models import Users, Projects, Tasks, Priority, Status

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello Lola !"}


# User Endpoints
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

# Project Endpoints
@app.get("/projects", response_model=list[ProjectResponse])
def get_projects() -> list[ProjectResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Projects)
        )

        projects = result.all()

    return projects

@app.patch("/projects/{project_id}", response_model=ProjectResponse)
def update_project(project_id: int, project_data: ProjectUpdate):
    with SessionLocal.begin() as session:
        project = session.get(Projects, project_id)

        for key, value in project_data.model_dump(exclude_unset=True).items():
            setattr(project, key, value)

        session.flush()
        session.refresh(project)

        return ProjectResponse.model_validate(project)

# Task Endpoints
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

@app.patch("/tasks/{task_id}", response_model=TasksResponse)
def update_task(task_id: int, task_data: TasksUpdate):
    with SessionLocal.begin() as session:
        task = session.get(Tasks, task_id)

        for key, value in task_data.model_dump(exclude_unset=True).items():
            setattr(task, key, value)

        session.flush()
        session.refresh(task)

        return TasksResponse.model_validate(task)

# Priority Endpoints
@app.get("/priority", response_model=list[PriorityResponse])
def get_priortiy() -> list[PriorityResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Priority)
        )

        priorities = result.all()

    return priorities

# Status Endpoints
@app.get("/status", response_model=list[StatusResponse])
def get_status() -> list[StatusResponse]:
    with SessionLocal() as session:
        result = session.scalars(
            select(Status)
        )

        statuses = result.all()

    return statuses