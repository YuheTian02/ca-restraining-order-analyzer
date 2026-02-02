"""
Application configuration
"""

from typing import List
import os


class Settings:
    """Application settings"""
    app_name: str = "CA Legal Case Analyzer API"
    app_version: str = "1.0.0"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # CORS settings - can be overridden via environment variable
    cors_origins_env = os.getenv("CORS_ORIGINS", "")
    if cors_origins_env:
        cors_origins: List[str] = [origin.strip() for origin in cors_origins_env.split(",")]
    else:
        cors_origins: List[str] = [
            "http://localhost:5173",
            "http://localhost:3000",
            "https://yourdomain.com"
        ]


settings = Settings()

