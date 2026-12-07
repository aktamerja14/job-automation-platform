from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Job Application Automation Platform API"


settings = Settings()
