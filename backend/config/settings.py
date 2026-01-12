import os
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).parent.parent

ENVIRONMENT = os.environ.setdefault("ENVIRONMENT", "dev")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / f".{ENVIRONMENT}.env", env_file_encoding="utf-8"
    )

    database_url: str = Field(..., env="DATABASE_URL")

    # Github
    github_client_id: str = Field(..., env="GITHUB_CLIENT_ID")
    github_client_secret: str = Field(..., env="GITHUB_CLIENT_SECRET")
