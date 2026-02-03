"""
Data Models for the Tasks API

Pydantic models define the structure and validation rules for our data.
They automatically validate incoming data and generate JSON schemas for documentation.
"""

from ast import pattern
from pydantic import BaseModel, Field
from typing import Optional

class User(BaseModel):
    """
    Main User model representing a user in the system.
    
    Attributes:
        id: Unique identifier for the user (auto-generated)
        username: The user's login name
        email: The user's email address
        full_name: The user's full name
    """
    id: int = Field(..., description="Unique identifier for the user")
    username: str = Field(..., min_length=3, max_length=50, description="Username for login")
    email: str = Field(..., pattern=r'^\S+@\S+\.\S+$', description="User's email address")
    full_name: Optional[str] = Field(None, max_length=100, description="Full name of the user")

    class Config:
        # Example data shown in API documentation
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "johndoe",
                "email": "johndoe@gmail.com"
            }}
class Task(BaseModel):
    """
    Main Task model representing a to-do item.
    
    Attributes:
        id: Unique identifier for the task (auto-generated)
        title: Short title/name of the task
        description: Detailed description of what needs to be done
        completed: Boolean flag indicating if the task is finished
    """
    id: int = Field(..., description="Unique identifier for the task")
    title: str = Field(..., min_length=1, max_length=100, description="Task title")
    description: str = Field(..., max_length=500, description="Task description")
    completed: bool = Field(default=False, description="Task completion status")

    class Config:
        # Example data shown in API documentation
        json_schema_extra = {
            "example": {
                "id": 1,
                "title": "Learn FastAPI",
                "description": "Complete the GDG workshop on backend development",
                "completed": False
            }
        }


class TaskCreate(BaseModel):
    """
    Model for creating a new task (without ID, as it's auto-generated).
    """
    title: str = Field(..., min_length=1, max_length=100, description="Task title")
    description: str = Field(..., max_length=500, description="Task description")
    completed: bool = Field(default=False, description="Task completion status")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Learn FastAPI",
                "description": "Complete the GDG workshop on backend development",
                "completed": False
            }
        }


class TaskUpdate(BaseModel):
    """
    Model for updating an existing task.
    All fields are optional to allow partial updates.
    """
    title: Optional[str] = Field(None, min_length=1, max_length=100, description="Task title")
    description: Optional[str] = Field(None, max_length=500, description="Task description")
    completed: Optional[bool] = Field(None, description="Task completion status")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Learn FastAPI - Updated",
                "completed": True
            }
        }
