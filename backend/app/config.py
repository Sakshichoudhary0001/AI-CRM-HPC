"""Application configuration."""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    database_url: str = "sqlite:///./crm_hcp.db"
    groq_api_key: str = ""
    primary_llm_model: str = "gemma2-9b-it"
    fallback_llm_model: str = "llama-3.3-70b-versatile"
    cors_origins: str = "http://localhost:3000,http://localhost:3001"
    
    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    class Config:
        env_file = ".env"

settings = Settings()
