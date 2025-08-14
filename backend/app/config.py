from pydantic_settings import BaseSettings
from typing import List, Optional
from pydantic import field_validator
import os


class Settings(BaseSettings):
    # Application settings
    app_name: str = "Doctor Assistant"
    app_version: str = "1.0.0"
    debug: bool = True
    environment: str = "development"
    
    # Database settings
    database_url: str = "mysql://doctor_user:doctor_password@localhost:3306/doctor_assistant"
    database_host: str = "localhost"
    database_port: int = 3306
    database_name: str = "doctor_assistant"
    database_user: str = "doctor_user"
    database_password: str = "doctor_password"
    
    # OpenAI settings
    openai_api_key: str = ""
    openai_model: str = "gpt-4o"
    openai_max_tokens: int = 1000
    
    # JWT settings
    jwt_secret_key: str = ""
    jwt_algorithm: str = "HS256"
    jwt_access_token_expire_minutes: int = 30
    
    # CORS settings
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    
    # Redis settings
    redis_url: str = "redis://localhost:6379"
    
    # Security settings
    secret_key: str = ""
    bcrypt_rounds: int = 12
    
    # Logging settings
    log_level: str = "INFO"
    log_file: str = "logs/app.log"
    
    @field_validator('cors_origins', mode='after')
    @classmethod
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Create settings instance
settings = Settings() 