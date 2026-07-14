from pydantic_settings import BaseSettings
from typing import ClassVar


class Settings(BaseSettings):
    SECRET_KEY: str = "rahasia_super_aman_ganti_di_production_123"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config: ClassVar[dict] = {"env_file": ".env", "env_file_encoding": "utf-8"}


settings = Settings()
