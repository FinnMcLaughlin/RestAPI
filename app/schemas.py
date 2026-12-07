from datetime import date
from pydantic import BaseModel, AliasPath, Field, ConfigDict


# Status Schemas #
class StatusResponse(BaseModel):
    status: str

# Priority Schemas #
class PriorityResponse(BaseModel):
    priority: str

# User Schemas #
class UserResponse(BaseModel):
    name: str
    role: str

class UserCreate(BaseModel):
    name: str
    role: str

# Project Schemas #
class ProjectResponse(BaseModel):
    name: str
    description: str
    start_date: date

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