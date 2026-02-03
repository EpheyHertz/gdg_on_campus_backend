"""
GDG Backend Tasks API - Main Application

This is the entry point for our FastAPI application.
It sets up the API, includes routers, and configures the application.

Author: GDG Campus Workshop
Purpose: Teaching REST API fundamentals with FastAPI
"""

# from os import sync
import os 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import tasks, external,auth

# Create the FastAPI application instance
app = FastAPI(
    title="GDG Backend Tasks API",
    description="""
    A beginner-friendly REST API built with FastAPI for GDG Campus workshops.
    
    This API demonstrates:
    - **CRUD operations** (Create, Read, Update, Delete) for managing tasks
    - **REST principles** (proper HTTP methods and status codes)
    - **External API integration** (fetching data from public APIs)
    
    Perfect for learning backend development fundamentals!
    """,
    version="1.0.0",
    contact={
        "name": "GDG Campus",
        "url": "https://gdg.community.dev/",
    }
)

# Add CORS middleware to allow requests from web browsers
# CORS = Cross-Origin Resource Sharing
# This is needed if you want to call your API from a web frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Include routers - this connects our endpoint modules to the main app
app.include_router(auth.router)
app.include_router(tasks.router)      # Adds all /tasks endpoints
app.include_router(external.router)   # Adds all /external endpoints


@app.get("/", tags=["Root"])
async def root():
    """
    **Root endpoint - Welcome message**
    
    This is the home page of our API.
    It provides basic information and links to documentation.
    """
    return {
        "message": "Welcome to GDG Backend Tasks API! 🚀",
        "description": "A FastAPI project for learning REST, CRUD, and API integrations",
        "docs": "/docs",  # Interactive API documentation (Swagger UI)
        "redoc": "/redoc",  # Alternative documentation (ReDoc)
        "endpoints": {
            "tasks": "/tasks",
            "external_apis": "/external"
        }
    }


@app.get("/health", tags=["Root"])
async def health_check():
    """
    **Health check endpoint**
    
    Used to verify that the API is running properly.
    Useful for monitoring and deployment systems.
    """
    return {
        "status": "healthy",
        "message": "API is running successfully"
    }

def calculate_sum(a: int, b: int) -> int:
    """
    **Utility function to calculate sum**
    
    A simple synchronous function that adds two integers.
    This demonstrates that FastAPI can handle both async and sync functions.
    """
    return a + b

app.get("/sync-example", tags=["Examples"])
async def sync_endpoint():
    """
    **Synchronous endpoint example**
    
    Demonstrates a synchronous function in FastAPI.
    """
    sum= await calculate_sum(5, 10)

    return {
        "message": f"Hello the sum is {sum}"
    }

# This block runs when you execute this file directly (not when imported)
if __name__ == "__main__":
    import uvicorn
    
    # Run the application with uvicorn server
    # reload=True enables auto-reload when code changes (useful for development)
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
