# Main.py
from fastapi import FastAPI
from sqlalchemy import text
from app.database import engine
from app.schemas import UserResponse

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello Lola !"}


@app.get("/users", response_model=list[UserResponse])
def get_users() -> list[UserResponse]:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT name, role FROM users")
        )

        users = result.mappings().all()

    return users