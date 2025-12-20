from fastapi import FastAPI, HTTPException, Path, Query
from typing import Dict, Optional
from models import WeatherResponse, ErrorResponse
from services.weather import weather_service

# Create FastAPI application instance
app = FastAPI(
    title="Weather API",
    description="A simple weather application API built with FastAPI that provides real-time weather data",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Root endpoint - Health check
@app.get("/", tags=["Health"])
async def root() -> Dict[str, str]:
    """
    Health check endpoint to verify the API is running.
    
    Returns:
        dict: A welcome message and API status
    """
    return {
        "message": "Welcome to Weather API",
        "status": "healthy",
        "version": "1.0.0",
        "endpoints": {
            "docs": "/docs",
            "weather": "/weather/{city}"
        }
    }

# Additional health check endpoint
@app.get("/health", tags=["Health"])
async def health_check() -> Dict[str, str]:
    """
    Detailed health check endpoint.
    
    Returns:
        dict: API health status
    """
    return {
        "status": "ok",
        "service": "Weather API",
        "message": "Service is running successfully"
    }

# Weather endpoint - Get weather by city
@app.get(
    "/weather/{city}",
    response_model=WeatherResponse,
    responses={
        200: {"description": "Successful response with weather data"},
        404: {"model": ErrorResponse, "description": "City not found"},
        500: {"model": ErrorResponse, "description": "Internal server error"}
    },
    tags=["Weather"]
)
async def get_weather(
    city: str = Path(..., description="Name of the city", min_length=1, max_length=100),
    country: Optional[str] = Query(None, description="Two-letter country code (e.g., US, GB)", min_length=2, max_length=2)
) -> WeatherResponse:
    """
    Get current weather information for a specific city.
    
    **Example requests:**
    - `/weather/London`
    - `/weather/Paris?country=FR`
    - `/weather/New York`
    
    Args:
        city: Name of the city (required)
        country: Optional two-letter country code for more precise results
    
    Returns:
        WeatherResponse: Current weather data including temperature, humidity, description, etc.
    
    Raises:
        HTTPException: If city is not found or API request fails
    """
    try:
        weather_data = weather_service.get_weather_by_city(city, country)
        return weather_data
    except HTTPException:
        # Re-raise HTTP exceptions from the service
        raise
    except Exception as e:
        # Catch any unexpected errors
        raise HTTPException(
            status_code=500,
            detail=f"An unexpected error occurred: {str(e)}"
        )
