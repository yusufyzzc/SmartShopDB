"""Application configuration management."""
import os
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Database
    database_url: str = "postgresql://smartshop:smartshop123@localhost:5432/smartshopdb"
    
    # Application
    port: int = 8000
    secret_key: str = "dev-secret-key-change-in-production"
    debug: bool = True
    
    # CORS
    cors_origins: list[str] = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
