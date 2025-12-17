from pydantic_settings import BaseSettings, SettingsConfigDict
from urllib.parse import quote_plus


class Settings(BaseSettings):
  app_name: str

  postgres_host: str
  postgres_port: int
  postgres_db: str
  postgres_user: str
  postgres_password: str

  aws_region: str
  sns_topic_email_arn: str | None = None

  notification_provider: str

  model_config = SettingsConfigDict(
    env_file = ".env",
    env_file_encoding = "utf-8",
    extra = "ignore"
  )

  @property
  def postgres_dsn(self) -> str:
    safe_password = quote_plus(self.postgres_password)
    return (
      f"postgresql+psycopg2://{self.postgres_user}:{safe_password}"
      f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
    )

settings = Settings()
