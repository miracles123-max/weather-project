from pydantic import BaseModel, Field
from typing import Optional


class WeatherRequest(BaseModel):
    """
    Request model for weather queries.
    
    Attributes:
        city: Name of the city (required, 1-100 characters)
        country_code: Optional 2-letter country code (e.g., 'US', 'GB')
    """
    city: str = Field(..., min_length=1, max_length=100, description="City name")
    country_code: Optional[str] = Field(
        None, 
        min_length=2, 
        max_length=2, 
        description="Two-letter country code (ISO 3166)"
    )


class WeatherResponse(BaseModel):
    """
    Response model containing weather information.
    
    Attributes:
        city: Name of the city
        country: Country code
        temperature: Current temperature in Celsius
        feels_like: "Feels like" temperature in Celsius
        humidity: Humidity percentage (0-100)
        description: Weather description (e.g., "clear sky", "light rain")
        icon: Weather icon code
        wind_speed: Wind speed in meters/second
    """
    city: str
    country: str
    temperature: float = Field(..., description="Temperature in Celsius")
    feels_like: float = Field(..., description="Feels like temperature in Celsius")
    humidity: int = Field(..., ge=0, le=100, description="Humidity percentage")
    description: str = Field(..., description="Weather description")
    icon: str = Field(..., description="Weather icon code")
    wind_speed: float = Field(..., description="Wind speed in m/s")


class ErrorResponse(BaseModel):
    """
    Error response model.
    
    Attributes:
        error: Error message
        detail: Additional error details
    """
    error: str
    detail: Optional[str] = None
