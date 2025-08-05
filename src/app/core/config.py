"""
Application configuration module.
"""
from typing import Any, List, Optional, Union
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings
import json


class Settings(BaseSettings):
    # Application
    APP_NAME: str = Field(default="FastAPI Template", alias="APP_NAME")
    APP_VERSION: str = Field(default="0.1.0", alias="APP_VERSION")
    DEBUG: bool = Field(default=False, alias="DEBUG")
    ENVIRONMENT: str = Field(default="production", alias="ENVIRONMENT")
    
    # Server
    HOST: str = Field(default="0.0.0.0", alias="HOST")
    PORT: int = Field(default=8000, alias="PORT")
    WORKERS: int = Field(default=1, alias="WORKERS")
    RELOAD: bool = Field(default=False, alias="RELOAD")
    
    # API
    API_V1_PREFIX: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = Field(..., alias="SECRET_KEY")
    ALGORITHM: str = Field(default="HS256", alias="ALGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=30, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = Field(default=[], alias="CORS_ORIGINS")
    
    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str):
            if v.startswith("["):
                # Parse JSON array
                try:
                    return json.loads(v)
                except json.JSONDecodeError:
                    return []
            else:
                # Split comma-separated values
                return [i.strip() for i in v.split(",") if i.strip()]
        elif isinstance(v, list):
            return v
        return []
    
    # Database
    DATABASE_URL: Optional[str] = Field(None, alias="DATABASE_URL")
    
    # Redis
    REDIS_URL: Optional[str] = Field(None, alias="REDIS_URL")
    
    # Logging
    LOG_LEVEL: str = Field(default="INFO", alias="LOG_LEVEL")
    LOG_FORMAT: str = Field(default="json", alias="LOG_FORMAT")
    
    model_config = {
        "case_sensitive": True,
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "allow"  # Allow extra fields temporarily for debugging
    }


settings = Settings()