import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # SEC Ingress Identity Compliance (Required by the SEC)
    SEC_IDENTITY_USER: str = Field("Your Name your.email@example.com", env="SEC_IDENTITY_USER")
    
    # Core Infrastructure URIs
    DATABASE_URL: str = Field("postgresql://postgres:postgres@localhost:5432/fin_agent_db", env="DATABASE_URL")
    REDIS_URL: str = Field("redis://localhost:6337/0", env="REDIS_URL")
    
    # LLM Settings
    GEMINI_API_KEY: str = Field(..., env="GEMINI_API_KEY")
    LLM_MODEL: str = "gemini-1.5-pro"
    
    # Alternative Provider Backups
    ALPHA_VANTAGE_API_KEY: Optional[str] = Field(None, env="ALPHA_VANTAGE_API_KEY")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()