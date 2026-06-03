from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Logistics AI Chat"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = "CHANGE_THIS_IN_PRODUCTION"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ALGORITHM: str = "HS256"
    
    # Database
    MONGODB_URL: str = "mongodb://localhost:27017"
    DATABASE_NAME: str = "logistics_ai_db"
    
    # Gemini
    GEMINI_API_KEY: str = "AIzaSyCrZrLOO7-4N0kOf3M68ZoBgrJP_bL94co"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
