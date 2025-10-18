"""
Tasks Router - CRUD Operations

This module contains all the REST API endpoints for managing tasks.
CRUD stands for: Create, Read, Update, Delete
"""

from fastapi import APIRouter, HTTPException, status
from models import Task, TaskCreate, TaskUpdate
from typing import List

# Create a router instance - this groups related endpoints together
router = APIRouter(
    prefix="/tasks",  # All routes will start with /tasks
    tags=["Tasks"]    # Shown in API documentation
)

# In-memory storage - a simple list to store our tasks
# In a real application, this would be a database
tasks_db: List[Task] = [
    Task(id=1, title="Setup FastAPI", description="Install FastAPI and dependencies", completed=True),
    Task(id=2, title="Learn REST APIs", description="Understand GET, POST, PUT, DELETE methods", completed=False),
    Task(id=3, title="Build CRUD endpoints", description="Create endpoints for task management", completed=False),
]

# Counter to generate unique IDs for new tasks
next_id = 4


@router.get("/", response_model=List[Task], summary="Get all tasks")
async def get_all_tasks():
    """
    **READ operation - Get all tasks**
    
    Returns a list of all tasks in the system.
    This is a GET request, which is used to retrieve data without modifying it.
    """
    return tasks_db


@router.get("/{task_id}", response_model=Task, summary="Get a single task by ID")
async def get_task(task_id: int):
    """
    **READ operation - Get a specific task**
    
    Retrieves a single task by its ID.
    - **task_id**: The unique identifier of the task to retrieve
    
    Returns 404 if the task doesn't exist.
    """
    # Search for the task in our in-memory database
    for task in tasks_db:
        if task.id == task_id:
            return task
    
    # If task not found, raise an HTTP 404 error
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found"
    )


@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED, summary="Create a new task")
async def create_task(task: TaskCreate):
    """
    **CREATE operation - Add a new task**
    
    Creates a new task with the provided information.
    This is a POST request, which is used to create new resources.
    
    The ID is automatically generated and assigned to the new task.
    Returns the newly created task with status code 201 (Created).
    """
    global next_id
    
    # Create a new task with an auto-generated ID
    new_task = Task(
        id=next_id,
        title=task.title,
        description=task.description,
        completed=task.completed
    )
    
    # Add the task to our database
    tasks_db.append(new_task)
    
    # Increment the ID counter for the next task
    next_id += 1
    
    return new_task


@router.put("/{task_id}", response_model=Task, summary="Update an existing task")
async def update_task(task_id: int, task_update: TaskUpdate):
    """
    **UPDATE operation - Modify an existing task**
    
    Updates a task with the provided information.
    This is a PUT request, which is used to update existing resources.
    
    - **task_id**: The ID of the task to update
    - Only the fields provided in the request will be updated
    - Returns the updated task
    """
    # Find the task to update
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            # Create updated task, keeping unchanged fields from original
            updated_task = task.copy(update=task_update.dict(exclude_unset=True))
            tasks_db[index] = updated_task
            return updated_task
    
    # If task not found, raise an HTTP 404 error
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found"
    )


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a task")
async def delete_task(task_id: int):
    """
    **DELETE operation - Remove a task**
    
    Deletes a task from the system.
    This is a DELETE request, which is used to remove resources.
    
    - **task_id**: The ID of the task to delete
    - Returns 204 No Content on success (nothing to return after deletion)
    """
    # Find and remove the task
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(index)
            return  # 204 No Content - successful deletion
    
    # If task not found, raise an HTTP 404 error
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Task with id {task_id} not found"
    )
