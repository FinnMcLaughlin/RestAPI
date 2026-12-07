from datetime import date
from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, Date, ForeignKey

# User #
class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(String(255))

    tasks: Mapped[list["Tasks"]] = relationship(back_populates="user")

# Project #
class Projects(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    start_date: Mapped[date] = mapped_column(Date)

    tasks: Mapped[list["Tasks"]] = relationship(back_populates="project")

# Tasks #
class Tasks(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"))
    project: Mapped["Projects"] = relationship(back_populates="tasks")

    user_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    user: Mapped["Users"] = relationship(back_populates="tasks")

    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    created_at: Mapped[date] = mapped_column(Date)
    due_date: Mapped[date] = mapped_column(Date)

    status_id: Mapped[int | None] = mapped_column(ForeignKey("status.id"), nullable=True)
    status_value: Mapped["Status | None"] = relationship(back_populates="tasks")

    priority_id: Mapped[int | None] = mapped_column(ForeignKey("priority.id"), nullable=True)
    priority_value: Mapped["Priority | None"] = relationship(back_populates="tasks")

# Status #
class Status(Base):
    __tablename__ = "status"

    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[str] = mapped_column(String(255))

    tasks: Mapped[list["Tasks"]] = relationship(back_populates="status_value")

# Priority #
class Priority(Base):
    __tablename__ = "priority"

    id: Mapped[int] = mapped_column(primary_key=True)
    priority: Mapped[str] = mapped_column(String(255))

    tasks: Mapped[list["Tasks"]] = relationship(back_populates="priority_value")