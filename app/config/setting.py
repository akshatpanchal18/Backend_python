from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    ACCESS_TOKEN_SECRET:str
    ACCESS_TOKEN_EXPIRE_MINUTES:int

    REFRESH_TOKEN_SECRET:str
    REFRESH_TOKEN_EXPIRE_DAYS:int
    REDIS_URL:str

    ALGO:str="HS256"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()