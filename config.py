from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    The .env file should contain:
    - WEATHER_API_KEY: Your OpenWeatherMap API key
    - WEATHER_API_BASE_URL: Base URL for the weather API
    """
    weather_api_key: str
    weather_api_base_url: str = "https://api.openweathermap.org/data/2.5"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """
    Get application settings (cached).
    
    This function uses lru_cache to load settings only once,
    improving performance by avoiding repeated file reads.
    
    Returns:
        Settings: Application configuration settings
    """
    return Settings()
