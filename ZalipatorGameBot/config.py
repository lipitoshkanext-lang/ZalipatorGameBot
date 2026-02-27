from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseSettings, SecretStr


BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Settings(BaseSettings):
  """Настройки бота Залипатора."""

  BOT_TOKEN: SecretStr
  WEBAPP_URL: str

  class Config:
      env_file = BASE_DIR / ".env"
      env_file_encoding = "utf-8"
      case_sensitive = False


settings = Settings()

