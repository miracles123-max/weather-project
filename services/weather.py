import requests
from typing import Optional, Dict, Any
from fastapi import HTTPException
from models import WeatherResponse
from config import get_settings


class WeatherService:
    """
    Service class for interacting with OpenWeatherMap API.
    
    This class handles all communication with the external weather API,
    including making requests, handling responses, and error management.
    """
    
    def __init__(self):
        """Initialize the weather service with API settings."""
        self.settings = get_settings()
        self.base_url = self.settings.weather_api_base_url
        self.api_key = self.settings.weather_api_key
    
    def get_weather_by_city(self, city: str, country_code: Optional[str] = None) -> WeatherResponse:
        """
        Get current weather data for a specific city.
        
        Args:
            city: Name of the city
            country_code: Optional 2-letter country code (e.g., 'US', 'GB')
        
        Returns:
            WeatherResponse: Structured weather data
        
        Raises:
            HTTPException: If the API request fails or city is not found
        """
        # Build the location query
        location = f"{city},{country_code}" if country_code else city
        
        # Prepare API request parameters
        params = {
            "q": location,
            "appid": self.api_key,
            "units": "metric"  # Use Celsius for temperature
        }
        
        try:
            # Make request to OpenWeatherMap API
            response = requests.get(
                f"{self.base_url}/weather",
                params=params,
                timeout=10  # 10 second timeout
            )
            
            # Check if request was successful
            if response.status_code == 404:
                raise HTTPException(
                    status_code=404,
                    detail=f"City '{city}' not found. Please check the spelling and try again."
                )
            
            if response.status_code == 401:
                raise HTTPException(
                    status_code=500,
                    detail="Invalid API key. Please check your configuration."
                )
            
            # Raise exception for other error status codes
            response.raise_for_status()
            
            # Parse JSON response
            data = response.json()
            
            # Transform API response to our model
            return self._transform_response(data)
        
        except requests.exceptions.Timeout:
            raise HTTPException(
                status_code=504,
                detail="Weather service request timed out. Please try again."
            )
        
        except requests.exceptions.RequestException as e:
            raise HTTPException(
                status_code=503,
                detail=f"Failed to connect to weather service: {str(e)}"
            )
    
    def _transform_response(self, data: Dict[str, Any]) -> WeatherResponse:
        """
        Transform OpenWeatherMap API response to our WeatherResponse model.
        
        Args:
            data: Raw API response data
        
        Returns:
            WeatherResponse: Structured weather data
        """
        return WeatherResponse(
            city=data["name"],
            country=data["sys"]["country"],
            temperature=round(data["main"]["temp"], 1),
            feels_like=round(data["main"]["feels_like"], 1),
            humidity=data["main"]["humidity"],
            description=data["weather"][0]["description"],
            icon=data["weather"][0]["icon"],
            wind_speed=round(data["wind"]["speed"], 1)
        )


# Create a singleton instance
weather_service = WeatherService()
