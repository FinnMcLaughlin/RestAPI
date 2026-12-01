# RestAPI
A RESTful API built with FastAPI and PostgreSQL
for managing projects, tasks, and users.

The application allows users to create projects,
create and assign tasks related to the projects, manage task statuses, and organize project-related activities.

The goal of the project is to build a Production-grade REST API as part of a professional portfolio to demonstrate technical skills and experience in backend development. It is also intended to serve as a reusable API foundation for future portfolio-related projects.

## Technologies
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn
- Docker (Compose)
- Git

## Project Structure
```
RestAPI/
│
├── .venv/
│
├── app/
│   ├── database.py
│   ├── main.py
│   └── schemas.py
│
├── .dockerignore
├── .env
├── .gitignore
├── docker-compose.yaml
├── Dockerfile
├── LICENSE
├── README.md
└── requirements.txt
```