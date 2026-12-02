# Main.py
from http.client import HTTPException
from fastapi import FastAPI
from sqlalchemy import select, insert
from app.database import engine
from app.schemas import UserResponse, UserCreate
from app.models import User

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello Lola !"}


@app.get("/users", response_model=list[UserResponse])
def get_users() -> list[UserResponse]:
    with engine.connect() as connection:
        result = connection.execute(
            select(User)
        )

        users = result.mappings().all()

    return users

@app.get("/users/{user_name}", response_model=UserResponse)
def get_user(user_name: str) -> UserResponse:
    with engine.connect() as connection:
        result = connection.execute(
            select(User).where(User.name == user_name.capitalize())
        )

        user = result.mappings().one_or_none()

    return user

@app.post("/users")
def create_user(user: UserCreate):
    with engine.begin() as connection:
        # result = connection.execute(
        #     text("INSERT INTO users (name, role) VALUES (:name, :role)"),
        #     {"name": user.name, "role": user.role},
        # )

        result = connection.execute(
            insert(User).values(
                name=user.name,
                role=user.role
            ).returning(
                User.id,
                User.name,
                User.role
            )
        )

        if result.rowcount != 1:
            raise HTTPException(
                status_code=500,
                detail="Unable to create user!"
            )
        else:
            new_user = result.mappings().one()

    return {
        "message": "User created successfully!",
        "id": new_user.id,
        "name": new_user.name,
        "role": new_user.role
    }