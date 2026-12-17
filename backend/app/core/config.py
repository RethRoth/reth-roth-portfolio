from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Reth Roth Portfolio & Workspace"
    DATABASE_URL: str = "sqlite:///./data/workspace.db"
    SECRET_KEY: str = "change-this-secret-key-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

settings = Settings()
