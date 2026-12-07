from datetime import date
from pydantic import BaseModel, AliasPath, Field, ConfigDict


# Status Schemas #
class StatusResponse(BaseModel):
    status: str

class StatusCreate(BaseModel):
    status: str

class StatusUpdate(BaseModel):
    status: str

# Priority Schemas #
class PriorityResponse(BaseModel):
    priority: str

class PriorityCreate(BaseModel):
    priority: str

class PriorityUpdate(BaseModel):
    priority: str

# User Schemas #
class UserResponse(BaseModel):
    name: str
    role: str

class UserCreate(BaseModel):
    name: str
    role: str

class UserUpdate(BaseModel):
    name: str | None = None
    role: str | None = None

# Project Schemas #
class ProjectResponse(BaseModel):
    name: str
    description: str
    start_date: date | None

class ProjectUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    start_date: date | None = None

# Task Schemas #
class TasksResponse(BaseModel):
    name: str
    description: str
    project: str = Field(
        validation_alias=AliasPath("project", "name")
    )
    status: str | None = Field(
        default=None,
        validation_alias=AliasPath("status_value", "status")
    )
    priority: str | None= Field(
        default=None,
        validation_alias=AliasPath("priority_value", "priority")
    )

    model_config = ConfigDict(from_attributes=True)

class TasksUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    project_id: int | None = None
    status_id: int | None = None
    priority: int | None = None