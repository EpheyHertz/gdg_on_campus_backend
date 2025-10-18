"""
External APIs Router

This module demonstrates how to integrate with external APIs.
We'll fetch data from free, public APIs and return it to our users.
"""

from fastapi import APIRouter, HTTPException, status
import requests

# Create a router for external API endpoints
router = APIRouter(
    prefix="/external",
    tags=["External APIs"]
)


# @router.get("/quote", summary="Get a random inspirational quote")
# async def get_random_quote():
#     """
#     **External API Integration - Random Quote**
    
#     Fetches a random inspirational quote from the Quotable API.
#     This demonstrates how to make HTTP requests to external services.
    
#     External API: https://api.quotable.io/random
#     """
#     try:
#         # Make a GET request to the external API
#         response = requests.get("https://api.quotable.io/random", timeout=5)
        
#         # Check if the request was successful (status code 200)
#         response.raise_for_status()
        
#         # Parse the JSON response
#         data = response.json()
        
#         # Return formatted data to the user
#         return {
#             "quote": data.get("content"),
#             "author": data.get("author"),
#             "source": "Quotable API"
#         }
    
#     except requests.exceptions.RequestException as e:
#         # Handle any errors that occur during the request
#         raise HTTPException(
#             status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
#             detail=f"Unable to fetch quote from external API: {str(e)}"
#         )


@router.get("/joke", summary="Get a random joke")
async def get_random_joke():
    """
    **External API Integration - Random Joke**
    
    Fetches a random joke from the Official Joke API.
    Perfect for adding some humor to your application!
    
    External API: https://official-joke-api.appspot.com/random_joke
    """
    try:
        # Make a GET request to the jokes API
        response = requests.get(
            "https://official-joke-api.appspot.com/random_joke",
            timeout=5
        )
        
        response.raise_for_status()
        data = response.json()
        
        # Return formatted joke data
        return {
            "setup": data.get("setup"),
            "punchline": data.get("punchline"),
            "type": data.get("type"),
            "source": "Official Joke API"
        }
    
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Unable to fetch joke from external API: {str(e)}"
        )


@router.get("/weather/{city}", summary="Get weather information for a city")
async def get_weather(city: str):
    """
    **External API Integration - Weather Data**
    
    Fetches current weather information for a specified city.
    This uses the wttr.in service which provides weather data in JSON format.
    
    - **city**: Name of the city (e.g., "London", "NewYork", "Tokyo")
    
    External API: https://wttr.in/{city}?format=j1
    """
    try:
        # Make a GET request to the weather API
        # The ?format=j1 parameter requests JSON format
        response = requests.get(
            f"https://wttr.in/{city}?format=j1",
            timeout=5
        )
        
        response.raise_for_status()
        data = response.json()
        
        # Extract relevant weather information
        current_condition = data.get("current_condition", [{}])[0]
        
        return {
            "city": city,
            "temperature_c": current_condition.get("temp_C"),
            "temperature_f": current_condition.get("temp_F"),
            "weather_desc": current_condition.get("weatherDesc", [{}])[0].get("value"),
            "humidity": current_condition.get("humidity"),
            "feels_like_c": current_condition.get("FeelsLikeC"),
            "source": "wttr.in"
        }
    
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Unable to fetch weather data: {str(e)}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error parsing weather data: {str(e)}"
        )


@router.get("/dog-image", summary="Get a random dog image")
async def get_dog_image():
    """
    **External API Integration - Random Dog Image**
    
    Fetches a random dog image URL from the Dog CEO API.
    Great for adding some cuteness to your application!
    
    External API: https://dog.ceo/api/breeds/image/random
    """
    try:
        response = requests.get(
            "https://dog.ceo/api/breeds/image/random",
            timeout=5
        )
        
        response.raise_for_status()
        data = response.json()
        
        return {
            "image_url": data.get("message"),
            "status": data.get("status"),
            "source": "Dog CEO API"
        }
    
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Unable to fetch dog image: {str(e)}"
        )
