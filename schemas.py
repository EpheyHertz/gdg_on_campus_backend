from ast import pattern
from pydantic import BaseModel, Field
from typing import Optional

class UserCreate(BaseModel):
    """
    Model for creating a new user (without ID, as it's auto-generated).
    """
    username: str = Field(..., min_length=3, max_length=50, description="Username for login")
    email: str = Field(..., pattern=r'^\S+@\S+\.\S+$', description="User's email address")
    full_name: Optional[str] = Field(None, max_length=100, description="Full name of the user")
    password: str = Field(..., min_length=6, description="User's password", error_msg="Password must be at least 6 characters long")

class TokenModel(BaseModel):
    """
    Model representing an authentication token.
    
    Attributes:
        access_token: The token string used for authentication
        token_type: The type of the token (e.g., "bearer")
    """
    access_token: str = Field(..., description="Access token for authentication")
    token_type: str = Field(..., description="Type of the token, e.g., 'bearer'")

class UserLogin(BaseModel):
    """
    Model for user login credentials.
    """
    username: str = Field(..., min_length=3, max_length=50, description="Username for login")
    password: str = Field(..., min_length=6, description="User's password")
    email: Optional[str] = Field(None, pattern=r'^\S+@\S+\.\S+$', description="User's email address", error_msg="Invalid email format")