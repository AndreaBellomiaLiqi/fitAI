from typing import Literal
from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseModel):
    scheme: Literal["postgresql"] = "postgresql"
    host: str
    port: int
    name: str
    user: str
    password: SecretStr


class Settings(BaseSettings):
    db: DatabaseSettings

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter='__',
        extra='ignore',
    )


settings = Settings()  # type: ignore
